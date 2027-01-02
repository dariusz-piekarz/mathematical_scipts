"""CI-only external lifecycle evidence; never a model launcher or API.

Run the driver as root on a disposable systemd/cgroup-v2 test host. Each
workload runs as the explicitly supplied non-root UID/GID. The fixed fixture
deliberately leaves SIGTERM-resistant descendants behind. Only systemd,
outside the main controller, can remove them after that controller dies.
Trusted checkout, Python, procfs, system manager and exclusive unit ownership
are prerequisites. No model, network connection or arbitrary command input.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import select
import signal
import subprocess
import sys
import tempfile
import time
import uuid


PREFIX = 'atlas-lean-lifecycle-'
RUNTIME_SECONDS = 8
MODES = ('exit', 'sigkill', 'timeout')
PROPERTIES = {
    'Type': 'exec', 'ExitType': 'main', 'Restart': 'no',
    'KillMode': 'control-group', 'KillSignal': 'SIGTERM',
    'TimeoutStopSec': '1s', 'SendSIGKILL': 'yes', 'FinalKillSignal': 'SIGKILL',
    'RuntimeMaxSec': str(RUNTIME_SECONDS), 'Delegate': 'yes',
    'MemoryAccounting': 'yes', 'NoNewPrivileges': 'yes',
}


def command(*args: str, check=True) -> subprocess.CompletedProcess:
    return subprocess.run(args, check=check, capture_output=True, text=True,
                          timeout=5, stdin=subprocess.DEVNULL)


def membership(pid: int) -> str:
    lines = Path(f'/proc/{pid}/cgroup').read_text(encoding='ascii').splitlines()
    entries = [line[3:] for line in lines if line.startswith('0::')]
    if len(entries) != 1 or not entries[0].startswith('/'):
        raise RuntimeError('Ambiguous native cgroup membership')
    return entries[0]


def idle() -> None:
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    while True:
        signal.pause()


def fixture(marker: Path, mode: str) -> None:
    """Fixed unprivileged workload; controller never cleans its descendants."""
    from backend.lean_cgroup import ProcessGroup

    if os.getuid() == 0 or os.getuid() != os.geteuid():
        raise RuntimeError('Fixture must run unprivileged')
    relative = membership(os.getpid())
    if re.fullmatch(r'/system.slice/atlas-lean-lifecycle-[a-f0-9]{32}\.service',
                    relative) is None:
        raise RuntimeError('Refusing unexpected service delegation')
    parent = Path('/sys/fs/cgroup' + relative)
    client = parent / 'client'
    client.mkdir()
    (client / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
    if not {'memory', 'cpu', 'pids'} <= set(
            (parent / 'cgroup.controllers').read_text(encoding='ascii').split()):
        raise RuntimeError('Missing native controllers')
    (parent / 'cgroup.subtree_control').write_text('+memory +cpu +pids', encoding='ascii')
    os.environ['MATLIB_LEAN_CGROUP_PARENT'] = str(parent)
    group = ProcessGroup.create(512, cpu_equivalents=1, task_limit=8)
    read_fd, write_fd = os.pipe2(os.O_CLOEXEC)
    runtime = os.fork()
    if runtime == 0:
        os.close(read_fd)
        (group.path / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        descendant = os.fork()
        if descendant == 0:
            os.setsid()  # Escape the process group, but never the service cgroup.
            os.write(write_fd, str(os.getpid()).encode('ascii'))
            os.close(write_fd)
            idle()
            os._exit(1)
        os.close(write_fd)
        idle()
        os._exit(1)
    os.close(write_fd)
    try:
        if not select.select([read_fd], [], [], 3)[0]:
            raise RuntimeError('Runtime fixture did not become ready')
        descendant = int(os.read(read_fd, 32))
    finally:
        os.close(read_fd)
    temporary = marker.with_suffix('.tmp')
    temporary.write_text(json.dumps({'pids': [os.getpid(), runtime, descendant],
                                     'group': str(group.path)}), encoding='ascii')
    temporary.replace(marker)
    ready_deadline = time.monotonic() + 5
    while not marker.with_suffix('.release').exists():
        if time.monotonic() >= ready_deadline:
            raise RuntimeError('Driver did not pin fixture identities')
        time.sleep(.01)
    if mode == 'exit':
        os._exit(0)
    if mode == 'sigkill':
        os.kill(os.getpid(), signal.SIGKILL)
    idle()  # RuntimeMaxSec must also stop a controller ignoring SIGTERM.


def show(unit: str) -> dict[str, str]:
    fields = ('Type', 'ExitType', 'Restart', 'KillMode', 'KillSignal',
              'TimeoutStopUSec', 'SendSIGKILL', 'FinalKillSignal', 'RuntimeMaxUSec',
              'Delegate', 'NoNewPrivileges', 'MainPID', 'ControlGroup', 'Result',
              'ExecMainCode', 'ExecMainStatus', 'ActiveState', 'NRestarts')
    raw = command('systemctl', 'show', unit, '--property=' + ','.join(fields)).stdout
    return dict(line.split('=', 1) for line in raw.splitlines())


def require_properties(state: dict[str, str]) -> None:
    expected = {'Type': 'exec', 'ExitType': 'main', 'Restart': 'no',
                'KillMode': 'control-group', 'KillSignal': '15',
                'TimeoutStopUSec': '1s', 'SendSIGKILL': 'yes',
                'FinalKillSignal': '9', 'RuntimeMaxUSec': f'{RUNTIME_SECONDS}s',
                'Delegate': 'yes', 'NoNewPrivileges': 'yes', 'NRestarts': '0'}
    if any(state.get(key) != value for key, value in expected.items()):
        raise RuntimeError('External lifecycle properties were not applied: ' + str(state))


def run_case(uid: int, gid: int, python: str, mode: str) -> dict:
    unit = PREFIX + uuid.uuid4().hex + '.service'
    relative = '/system.slice/' + unit
    root = Path('/sys/fs/cgroup' + relative)
    handles = []
    with tempfile.TemporaryDirectory(prefix=PREFIX) as directory:
        scratch = Path(directory)
        os.chown(scratch, uid, gid)
        marker = scratch / 'ready.json'
        try:
            command('systemd-run', '--quiet', '--unit=' + unit,
                    '--uid=' + str(uid), '--gid=' + str(gid),
                    '--working-directory=' + str(Path(__file__).resolve().parents[1]),
                    *('--property=' + key + '=' + value for key, value in PROPERTIES.items()),
                    python, '-m', 'scripts.lean_native_lifecycle_ci',
                    '--fixture', '--marker', str(marker), '--mode', mode)
            deadline = time.monotonic() + 5
            while not marker.exists():
                if time.monotonic() >= deadline:
                    raise RuntimeError('Native lifecycle readiness timed out')
                time.sleep(.02)
            with marker.open('rb') as stream:
                raw = stream.read(1025)
            if len(raw) > 1024:
                raise RuntimeError('Oversized fixture marker')
            data = json.loads(raw)
            pids = data['pids']
            if (type(pids) is not list or len(pids) != 3 or len(set(pids)) != 3
                    or any(type(pid) is not int or not 1 < pid < 2**31 for pid in pids)):
                raise RuntimeError('Invalid native fixture identities')
            group = Path(data['group'])
            if group.parent != root or not group.name.startswith('matlib-lean-'):
                raise RuntimeError('Fixture group escaped its service')
            for pid in pids:
                handles.append(os.pidfd_open(pid, 0))
            if select.select(handles, [], [], 0)[0]:
                raise RuntimeError('A fixture process exited before release')
            state = show(unit)
            require_properties(state)
            if state['MainPID'] != str(pids[0]) or state['ControlGroup'] != relative:
                raise RuntimeError('Wrong service controller identity')
            if membership(pids[0]) != relative + '/client' or any(
                    membership(pid) != relative + '/' + group.name for pid in pids[1:]):
                raise RuntimeError('Wrong native fixture membership')
            if os.getpgid(pids[2]) != pids[2]:
                raise RuntimeError('Descendant did not leave the controller process group')
            for pid in pids:
                with open(f'/proc/{pid}/status', 'rb') as stream:
                    status = stream.read(65537)
                if len(status) > 65536:
                    raise RuntimeError('Oversized process status')
                fields = dict(line.split(':', 1) for line in status.decode('ascii').splitlines())
                if (fields['Uid'].split() != [str(uid)] * 4
                        or fields['Gid'].split() != [str(gid)] * 4
                        or fields['NoNewPrivs'].strip() != '1'):
                    raise RuntimeError('Workload identities or privilege restriction changed')
            marker.with_suffix('.release').write_text('release', encoding='ascii')
            # One deadline for all identities, state and group removal. This is
            # a test tolerance, not a hard real-time guarantee from the kernel.
            deadline = time.monotonic() + RUNTIME_SECONDS + 6
            pending = set(handles)
            while pending:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise RuntimeError('External manager left fixture processes alive')
                ready, _, _ = select.select(list(pending), [], [], remaining)
                pending.difference_update(ready)
            while True:
                state = show(unit)
                if state['ActiveState'] in ('inactive', 'failed') and not root.exists():
                    break
                if time.monotonic() >= deadline:
                    raise RuntimeError('Service cgroup was not removed')
                time.sleep(.02)
            require_properties(state)
            # A clean main exit still has Result=timeout when resistant
            # descendants force stop-timeout escalation. Preserve that evidence.
            expected = {'exit': ('timeout', '1', '0'),
                        'sigkill': ('signal', '2', '9'),
                        'timeout': ('timeout', '2', '9')}[mode]
            if tuple(state.get(k) for k in ('Result', 'ExecMainCode', 'ExecMainStatus')) != expected:
                raise RuntimeError('Wrong external termination evidence: ' + str(state))
            return {'case': mode, 'processes_exited': 3, 'service_group_removed': True,
                    'result': state['Result'], 'main_code': state['ExecMainCode'],
                    'main_status': state['ExecMainStatus'],
                    'execution_allowed': False, 'certificate': False}
        finally:
            # Fixed, randomly named unit owned by this invocation only. Never
            # stop another service or alter host-wide controller configuration.
            try:
                command('systemctl', 'stop', unit)
                command('systemctl', 'reset-failed', unit, check=False)
            finally:
                for handle in handles:
                    os.close(handle)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--uid', type=int)
    parser.add_argument('--gid', type=int)
    parser.add_argument('--python', default=sys.executable)
    parser.add_argument('--fixture', action='store_true')
    parser.add_argument('--marker', type=Path)
    parser.add_argument('--mode', choices=MODES)
    args = parser.parse_args()
    if not sys.platform.startswith('linux') or not hasattr(os, 'pidfd_open'):
        raise RuntimeError('Native Linux systemd fixture required; no skipped success')
    if args.fixture:
        if args.marker is None or args.mode is None:
            parser.error('Fixed fixture requires marker and mode')
        fixture(args.marker, args.mode)
    else:
        if (os.geteuid() != 0 or args.uid is None or args.gid is None
                or not 0 < args.uid < 2**31 or not 0 < args.gid < 2**31
                or not Path(args.python).is_absolute()):
            parser.error('Root driver requires explicit non-root uid/gid and absolute trusted Python')
        for mode in MODES:
            print('ATLAS_NATIVE_EXTERNAL_LIFECYCLE_PASS ' + json.dumps(
                run_case(args.uid, args.gid, args.python, mode), sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
