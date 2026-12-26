"""One-shot Linux supervision of an already authorized prepared runtime.

Internal seam, never a launcher, sandbox, API or inference authorization gate.
The dedicated single-threaded caller transfers one private runtime cgroup and
socket, stays outside that group, trusts procfs/mounts and excludes other
writers. Observation runs in a fixed fork child; cleanup has its own explicit
budget. Text is withheld until both children are reaped and the group removed.
Kernel scheduling and uninterruptible tasks are not hard real-time guarantees.
"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path
import select
import signal
import socket
import stat
import struct
import time

from backend import lean_cgroup as cgroup
from backend import lean_local_inference_observer as observer
from backend import lean_local_inference_protocol as protocol
from backend import lean_local_process_identity as identity
from backend import lean_local_runtime as runtime

MAX_RESULT_BYTES = 512 * 1024
CLEANUP_SECONDS = 2.0
REAP_SECONDS = 1.0
_REQUIRED = {'pid', 'expected_runtime_sha256', 'expected_manifest_sha256', 'model_root_fd',
             'models_path', 'host_netns_fd', 'runtime_netns_fd', 'source_bindings', 'model_input',
             'expected_profile_sha256', 'expected_input_sha256', 'dependency_pins', 'expected_task_limit'}


class _Blocked(Exception):
    pass


def supported():
    return (identity.supported() and hasattr(os, 'fork') and hasattr(os, 'pipe2')
            and hasattr(signal, 'pidfd_send_signal'))


def _read(path, maximum):
    with open(path, 'rb', buffering=0) as stream:
        value = stream.read(maximum + 1)
    if len(value) > maximum:
        raise _Blocked('supervisor_inventory_exceeded')
    return value


def _single_threaded():
    rows = [line.split(b':', 1)[1].split() for line in
            _read('/proc/self/status', 65536).splitlines() if line.startswith(b'Threads:')]
    return rows == [[b'1']]


def _group_key(group):
    if type(group) is not cgroup.ProcessGroup or not isinstance(group.path, Path):
        raise _Blocked('supervisor_group_required')
    path = group.path
    root = cgroup.CGROUP_MOUNT.resolve(strict=True)
    if not path.is_absolute() or path.resolve(strict=True) != path:
        raise _Blocked('supervisor_group_path_invalid')
    relative = path.relative_to(root)
    if not relative.parts or not path.name.startswith('matlib-lean-'):
        raise _Blocked('supervisor_group_path_invalid')
    own = [line[3:] for line in _read('/proc/self/cgroup', 4096).splitlines() if line.startswith(b'0::')]
    target = b'/' + os.fsencode(relative.as_posix())
    if len(own) != 1 or own[0] == target or own[0].startswith(target + b'/'):
        raise _Blocked('supervisor_inside_runtime_group')
    info = path.stat(follow_symlinks=False)
    if not stat.S_ISDIR(info.st_mode):
        raise _Blocked('supervisor_group_path_invalid')
    return info.st_dev, info.st_ino


def _close_other_fds(keep):
    with os.scandir('/proc/self/fd') as entries:
        fds = []
        for item in entries:
            if len(fds) >= 4096 or not item.name.isascii() or not item.name.isdigit():
                raise _Blocked('supervisor_descriptor_inventory_invalid')
            fds.append(int(item.name))
    null = os.open('/dev/null', os.O_RDWR | os.O_CLOEXEC)
    try:
        for fd in (0, 1, 2):
            os.dup2(null, fd)
    finally:
        os.close(null)
    for fd in fds:
        if fd > 2 and fd not in keep:
            try:
                os.close(fd)
            except OSError:
                pass  # The scandir descriptor is already closed.


def _emit(fd, result):
    encoded = json.dumps(result, ensure_ascii=True, allow_nan=False, separators=(',', ':')).encode('ascii')
    if len(encoded) > MAX_RESULT_BYTES:
        encoded = b'{"status":"blocked","error":"supervisor_result_exceeded"}'
    os.set_blocking(fd, True)
    view = memoryview(encoded)
    while view:
        written = os.write(fd, view)
        if written <= 0:
            raise OSError('result pipe write failed')
        view = view[written:]


def _stop_and_reap(pid, pidfd):
    # Do this before waitpid: our unreaped child still owns the numeric PID.
    try:
        os.killpg(pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    try:
        if pidfd is None:
            os.kill(pid, signal.SIGKILL)
        else:
            signal.pidfd_send_signal(pidfd, signal.SIGKILL)
    except ProcessLookupError:
        pass
    end = time.monotonic() + REAP_SECONDS
    while True:
        waited, status = os.waitpid(pid, os.WNOHANG)
        if waited:
            return os.waitstatus_to_exitcode(status)
        if time.monotonic() >= end:
            raise _Blocked('supervisor_child_reap_unconfirmed')
        time.sleep(0.005)


def _phase(action, keep, deadline):
    """Fixed trusted action in an isolated process session, bounded result pipe."""
    incoming, outgoing = os.pipe2(os.O_CLOEXEC | os.O_NONBLOCK)
    pid = None
    pidfd = None
    failure = None
    data = bytearray()
    try:
        pid = os.fork()
        if pid == 0:
            try:
                os.setsid()
                _close_other_fds({outgoing, *keep})
                _emit(outgoing, action())
                os._exit(0)
            except BaseException:
                try:
                    _emit(outgoing, {'status': 'blocked', 'error': 'supervisor_child_failed'})
                finally:
                    os._exit(1)
        os.close(outgoing)
        outgoing = None
        pidfd = os.pidfd_open(pid, 0)
        eof = False
        while not (eof and identity._exited(pidfd)):
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise _Blocked('supervisor_deadline_exceeded')
            ready, _, _ = select.select([] if eof else [incoming], [], [], min(0.02, remaining))
            if ready:
                chunk = os.read(incoming, min(65536, MAX_RESULT_BYTES + 1 - len(data)))
                if not chunk:
                    eof = True
                data.extend(chunk)
                if len(data) > MAX_RESULT_BYTES:
                    raise _Blocked('supervisor_result_exceeded')
        if time.monotonic() >= deadline:
            raise _Blocked('supervisor_deadline_exceeded')
    except (OSError, ValueError, _Blocked) as exc:
        failure = exc
    finally:
        try:
            if pid is not None and pid > 0:
                code = _stop_and_reap(pid, pidfd)
        finally:
            os.close(incoming)
            if outgoing is not None:
                os.close(outgoing)
            if pidfd is not None:
                os.close(pidfd)
    if failure is not None:
        raise failure
    if code != 0:
        raise _Blocked('supervisor_child_failed')
    result = json.loads(bytes(data), object_pairs_hook=runtime._unique_pairs,
                        parse_constant=runtime._invalid_constant)
    if type(result) is not dict:
        raise _Blocked('supervisor_result_invalid')
    return result


def supervise_response(raw_profile, connection, *, group, observation, outer_deadline=None):
    """Consume socket and exclusively transferred group for one prepared request.

    observation contains observe_response's trusted keyword inputs except
    memory_group_path and outer_deadline, which are supplied here. Root and
    namespace descriptors remain caller-owned. No runtime is started here.
    This function must run in a dedicated single-threaded Linux supervisor.
    """
    base = {'status': 'blocked', 'output_text': None, 'observer_completed': False,
            'cleanup_status': 'not_owned', 'runtime_group_removed': False,
            'execution_allowed': False, 'certificate': False}
    if type(connection) is not socket.socket:
        return {**base, 'error': 'inference_socket_required'}
    owned = False
    started = time.monotonic()
    result = None
    error = None
    cleaned = False
    try:
        if not supported():
            raise _Blocked('supervisor_platform_unsupported')
        if not _single_threaded():
            raise _Blocked('supervisor_single_thread_required')
        if struct.unpack('ii', connection.getsockopt(socket.SOL_SOCKET, socket.SO_LINGER, 8))[0] != 0:
            raise _Blocked('supervisor_socket_linger_unsupported')
        key = _group_key(group)
        owned = True
        base['cleanup_status'] = 'unconfirmed'
        checked = runtime.validate_profile(raw_profile)
        if checked['status'] != 'profile_validated':
            raise _Blocked('profile_invalid')
        deadline = started + checked['profile']['limits']['timeout_seconds']
        if outer_deadline is not None:
            if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                raise _Blocked('invalid_deadline')
            deadline = min(deadline, outer_deadline)
        if (type(observation) is not dict or not _REQUIRED <= observation.keys()
                or not observation.keys() <= _REQUIRED | {'worker_pins'}):
            raise _Blocked('supervisor_observation_invalid')
        options = dict(observation)
        text = options['model_input']
        maximum = checked['profile']['limits']['max_input_bytes']
        if (type(text) is not str or len(text) > maximum or len(text.encode('utf-8')) > maximum):
            raise _Blocked('supervisor_input_limit_exceeded')
        fds = [connection.fileno(), *(options[name] for name in
               ('model_root_fd', 'host_netns_fd', 'runtime_netns_fd'))]
        if any(type(fd) is not int or fd < 3 for fd in fds):
            raise _Blocked('supervisor_descriptor_invalid')
        if time.monotonic() >= deadline:
            raise _Blocked('supervisor_deadline_exceeded')
        result = _phase(lambda: observer.observe_response(
            raw_profile, connection, memory_group_path=group.path, outer_deadline=deadline, **options),
            set(fds), deadline)
        base['observer_completed'] = True
    except (OSError, ValueError, TypeError, OverflowError, RecursionError, _Blocked) as exc:
        error = str(exc) if isinstance(exc, _Blocked) else 'supervisor_io_or_input_error'
    finally:
        # A rejected linger setting must not turn socket.close into a wait.
        try:
            connection.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack('ii', 0, 0))
        except OSError:
            pass
        connection.close()
        if owned:
            def cleanup():
                if _group_key(group) != key:
                    return {'removed': False}
                had_tasks = group.kill_and_remove()
                return {'removed': type(had_tasks) is bool}
            try:
                cleaned = _phase(cleanup, set(), time.monotonic() + CLEANUP_SECONDS).get('removed') is True
            except (OSError, ValueError, TypeError, OverflowError, RecursionError, _Blocked):
                cleaned = False
            base.update(cleanup_status='group_removed' if cleaned else 'unconfirmed',
                        runtime_group_removed=cleaned)
    if owned and not cleaned:
        return {**base, 'error': 'supervisor_cleanup_unconfirmed'}
    if error is not None:
        return {**base, 'error': error}
    text_size = 0
    if type(result) is dict and type(result.get('output_text')) is str:
        try:
            text_size = len(result['output_text'].encode('utf-8'))
        except UnicodeError:
            pass
    if (type(result) is not dict or result.get('status') != 'untrusted_text_with_snapshots'
            or result.get('snapshots_match') is not True or result.get('exchange_attempted') is not True
            or result.get('execution_allowed') is not False or result.get('certificate') is not False
            or type(result.get('output_text')) is not str or not result['output_text'].strip()
            or not 1 <= text_size <= protocol.MAX_REPLY_BYTES
            or not runtime._match(runtime._SHA, result.get('request_sha256'))):
        reason = result.get('error') if type(result) is dict else None
        return {**base, 'error': reason if type(reason) is str and 1 <= len(reason) <= 128
                else 'supervisor_observation_rejected'}
    return {**base, 'status': 'untrusted_text_after_cleanup', 'output_text': result['output_text'],
            'request_sha256': result.get('request_sha256'), 'error': None}
