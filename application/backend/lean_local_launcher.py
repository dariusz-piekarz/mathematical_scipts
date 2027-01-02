"""Internal controller for one trusted, prepared and already isolated launch.

No application adapter calls this module. The trusted external manager must
authorize execution, install namespace/mount/device/IPC restrictions, exclude
hostile writers/migrations and enforce whole-service termination on failure.
Membership sampling below does NOT attest systemd settings or authorization.
Only the existing pinned Ollama exec primitive is used; no callback, shell,
arbitrary argv or inherited runtime environment. Text grants no authority.
"""
from __future__ import annotations

import errno
import hashlib
import json
import math
import os
from pathlib import Path
import re
import select
import socket
import time

from backend import lean_cgroup as cgroup
from backend import lean_local_inference_observer as observer
from backend import lean_local_inference_protocol as protocol
from backend import lean_local_runtime as runtime
from backend import lean_local_runtime_binary as binary
from backend import lean_local_supervisor as supervisor

MAX_PREPARED_BYTES = 256 * 1024
_FIELDS = {'schema_version', 'profile_sha256', 'runtime_sha256', 'manifest_sha256',
           'executable', 'models', 'private_home', 'input', 'input_sha256',
           'source_bindings', 'dependency_pins', 'task_limit', 'deadline', 'service'}


class _Blocked(Exception):
    pass


def _deadline(value):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise _Blocked('launcher_deadline_invalid')
    return value


def _prepare(raw_profile, prepared, expected_sha256):
    if (type(prepared) is not bytes or not 1 <= len(prepared) <= MAX_PREPARED_BYTES
            or not runtime._match(runtime._SHA, expected_sha256)
            or hashlib.sha256(prepared).hexdigest() != expected_sha256):
        raise _Blocked('launcher_prepared_digest_mismatch')
    protocol._depth(prepared)
    description = json.loads(prepared.decode('utf-8'), object_pairs_hook=runtime._unique_pairs,
                             parse_constant=runtime._invalid_constant)
    if (type(description) is not dict or set(description) != _FIELDS
            or type(description['schema_version']) is not int or description['schema_version'] != 1):
        raise _Blocked('launcher_prepared_invalid')
    checked = runtime.validate_profile(raw_profile)
    if (checked['status'] != 'profile_validated'
            or checked['profile_sha256'] != description['profile_sha256']):
        raise _Blocked('launcher_profile_changed')
    for key in ('runtime_sha256', 'manifest_sha256'):
        if not runtime._match(runtime._SHA, description[key]):
            raise _Blocked('launcher_pin_required')
    plan = runtime.build_ollama_launch_plan(raw_profile, executable=description['executable'],
                                           models=description['models'],
                                           private_home=description['private_home'])
    if plan['status'] != 'launch_plan_prepared':
        raise _Blocked('launcher_paths_invalid')
    protocol.prepare_body(raw_profile, description['input'],
                          expected_profile_sha256=description['profile_sha256'],
                          expected_input_sha256=description['input_sha256'])
    # Copy and validate all launch/observation inputs before any process or IO.
    description['dependency_pins'] = observer._library_pins(description['dependency_pins'])
    sources = description['source_bindings']
    if (type(sources) is not list or not 1 <= len(sources) <= 16
            or any(type(pair) is not list or len(pair) != 2 for pair in sources)
            or any(not observer.maps._canonical_path(pair[0])
                   or not runtime._match(runtime._SHA, pair[1]) for pair in sources)
            or len({pair[0] for pair in sources}) != len(sources)):
        raise _Blocked('launcher_sources_invalid')
    description['source_bindings'] = tuple((Path(path), pin) for path, pin in sources)
    tasks = description['task_limit']
    if type(tasks) is not int or not 1 <= tasks <= cgroup.MAX_GROUP_TASKS:
        raise _Blocked('launcher_task_limit_invalid')
    _deadline(description['deadline'])
    service = description['service']
    if (type(service) is not dict or set(service) != {'path', 'identity'}
            or not observer.maps._canonical_path(service['path'])
            or type(service['identity']) is not list or len(service['identity']) != 2
            or any(type(value) is not int or value <= 0 for value in service['identity'])):
        raise _Blocked('launcher_service_invalid')
    return description, plan['launch_plan']['resource_request']


def _service(description):
    """Check kernel membership/identity only; manager policy remains trusted."""
    service = description['service']
    path = Path(service['path'])
    root = cgroup.CGROUP_MOUNT.resolve(strict=True)
    if (path.parent != root / 'system.slice' or path.resolve(strict=True) != path
            or re.fullmatch(r'atlas-lean-(?:runtime|cgroup)-[A-Za-z0-9-]+\.service', path.name) is None):
        raise _Blocked('launcher_service_path_invalid')
    info = path.stat(follow_symlinks=False)
    if [info.st_dev, info.st_ino] != service['identity']:
        raise _Blocked('launcher_service_replaced')
    own = [line[3:] for line in supervisor._read('/proc/self/cgroup', 4096).splitlines()
           if line.startswith(b'0::')]
    if own != [b'/' + os.fsencode(path.relative_to(root).as_posix()) + b'/client']:
        raise _Blocked('launcher_service_membership_mismatch')
    if cgroup._delegated_parent() != path:
        raise _Blocked('launcher_service_delegation_mismatch')


def _timely(deadline):
    if time.monotonic() >= deadline:
        raise _Blocked('launcher_deadline_exceeded')


def _connect(pidfd, incoming, deadline):
    """Wait for CLOEXEC pipe closure and a live local connection, never data."""
    message = bytearray()
    while True:
        _timely(deadline)
        readable, _, _ = select.select([incoming, pidfd], [], [], max(0, deadline-time.monotonic()))
        if incoming in readable:
            chunk = os.read(incoming, 1025-len(message))
            if chunk:
                message.extend(chunk)
                if len(message) > 1024:
                    raise _Blocked('launcher_child_result_exceeded')
                continue  # Drain refusal bytes through EOF even if child exited.
            else:
                if message:
                    error = message.decode('ascii')
                    raise _Blocked(error if re.fullmatch(r'[a-z_]{1,128}', error)
                                   else 'launcher_child_result_invalid')
                break
        if pidfd in readable:
            raise _Blocked('launcher_process_exited')
    while True:
        _timely(deadline)
        if select.select([pidfd], [], [], 0)[0]:
            raise _Blocked('launcher_process_exited')
        connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM | socket.SOCK_NONBLOCK)
        try:
            error = connection.connect_ex(('127.0.0.1', 11434))
            if error in (errno.EINPROGRESS, errno.EWOULDBLOCK, errno.EALREADY):
                readable, writable, _ = select.select([pidfd], [connection], [], max(0, deadline-time.monotonic()))
                if readable:
                    raise _Blocked('launcher_process_exited')
                _timely(deadline)
                error = connection.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR) if writable else errno.ETIMEDOUT
            if error == 0:
                _timely(deadline)
                return connection  # Observer authenticates PID/peer before any HTTP request.
            if error not in (errno.ECONNREFUSED, errno.EINTR):
                raise _Blocked('launcher_connection_failed')
        except BaseException:
            connection.close()
            raise
        connection.close()
        select.select([pidfd], [], [], min(.01, max(0, deadline-time.monotonic())))


def _exec_child(raw_profile, description, group, outgoing, descriptors, deadline):
    """Fixed trusted fork body; on success CLOEXEC closes the refusal channel."""
    try:
        os.setsid()
        supervisor._close_other_fds({outgoing, *descriptors})
        (group.path / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
        os.chdir(description['private_home'])
        fd = os.open(description['executable'], os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW | os.O_CLOEXEC)
        try:
            refused = binary.exec_pinned_ollama(
                raw_profile, fd, expected_runtime_sha256=description['runtime_sha256'],
                executable=description['executable'], models=description['models'],
                private_home=description['private_home'], host_netns_fd=descriptors[1],
                runtime_netns_fd=descriptors[2], memory_group_path=group.path,
                model_root_fd=descriptors[0], expected_manifest_sha256=description['manifest_sha256'],
                expected_task_limit=description['task_limit'], outer_deadline=deadline)
        finally:
            os.close(fd)
        error = refused.get('error', '')
        if type(error) is not str or re.fullmatch(r'[a-z_]{1,128}', error) is None:
            error = 'launcher_exec_rejected'
        os.write(outgoing, error.encode('ascii'))
    except BaseException:
        try:
            os.write(outgoing, b'launcher_child_failed')
        except OSError:
            pass
    os._exit(125)


def run_prepared(raw_profile: bytes, prepared: bytes, *, expected_prepared_sha256: str,
                 model_root_fd: int, host_netns_fd: int, runtime_netns_fd: int,
                 outer_deadline: float | None = None) -> dict:
    """One fixed internal launch in an already isolated external service.

    Caller-owned descriptors are duplicated. The byte envelope and its pin
    must come from the trusted preparation stage, never GUI/model output.
    The external manager must separately enforce trusted whole-service policy;
    cgroup membership does not prove KillMode, RuntimeMaxSec or approval.
    No worker subprocesses are authorized by this initial leader-only scope.
    """
    base = {'status': 'blocked', 'output_text': None, 'child_spawned': False,
            'runtime_reaped': False, 'launcher_cleanup_status': 'not_started',
            'execution_allowed': False, 'certificate': False}
    started = time.monotonic()
    group = None
    key = None
    pid = None
    pidfd = None
    incoming = outgoing = None
    descriptors = []
    connection = None
    result = None
    cleaned = False
    error = None
    try:
        if not supervisor.supported():
            raise _Blocked('launcher_platform_unsupported')
        if not supervisor._single_threaded():
            raise _Blocked('launcher_single_thread_required')
        if not binary._exec_identity_safe(supervisor._read('/proc/self/status', 65536),
                                          os.getuid(), os.getgid()) or os.getuid() == 0:
            raise _Blocked('launcher_identity_unsafe')
        description, resources = _prepare(raw_profile, prepared, expected_prepared_sha256)
        deadline = min(description['deadline'], started + resources['timeout_seconds'])
        if outer_deadline is not None:
            deadline = min(deadline, _deadline(outer_deadline))
        _timely(deadline)
        _service(description)
        for fd in (model_root_fd, host_netns_fd, runtime_netns_fd):
            if type(fd) is not int or fd < 3:
                raise _Blocked('launcher_descriptor_invalid')
            descriptors.append(os.dup(fd))
            os.set_inheritable(descriptors[-1], False)
        group = cgroup.ProcessGroup.create(resources['ram_mib'],
            cpu_equivalents=resources['cpu_equivalents'], task_limit=description['task_limit'])
        key = supervisor._group_key(group)
        base['launcher_cleanup_status'] = 'unconfirmed'
        _service(description)
        _timely(deadline)
        incoming, outgoing = os.pipe2(os.O_CLOEXEC | os.O_NONBLOCK)
        pid = os.fork()
        if pid == 0:
            _exec_child(raw_profile, description, group, outgoing, descriptors, deadline)
        base['child_spawned'] = True
        os.close(outgoing); outgoing = None
        pidfd = os.pidfd_open(pid, 0)
        connection = _connect(pidfd, incoming, deadline)
        _service(description)
        result = supervisor.supervise_response(raw_profile, connection, group=group, outer_deadline=deadline,
            observation=dict(pid=pid, expected_runtime_sha256=description['runtime_sha256'],
                expected_manifest_sha256=description['manifest_sha256'], model_root_fd=descriptors[0],
                models_path=description['models'], host_netns_fd=descriptors[1], runtime_netns_fd=descriptors[2],
                source_bindings=description['source_bindings'], model_input=description['input'],
                expected_profile_sha256=description['profile_sha256'],
                expected_input_sha256=description['input_sha256'],
                dependency_pins=description['dependency_pins'], expected_task_limit=description['task_limit']))
        connection = None  # Consumed by supervisor even on refusal.
        cleaned = result.get('runtime_group_removed') is True
        _service(description)
    except (OSError, ValueError, TypeError, OverflowError, RecursionError,
            _Blocked, supervisor._Blocked, observer._Blocked, cgroup.CgroupUnavailable) as exc:
        error = str(exc) if isinstance(exc, (_Blocked, supervisor._Blocked, observer._Blocked)) \
            else 'launcher_io_or_input_error'
    finally:
        if connection is not None:
            connection.close()
        if group is not None and not cleaned:
            def cleanup():
                if key is None or supervisor._group_key(group) != key:
                    return {'removed': False}
                return {'removed': type(group.kill_and_remove()) is bool}
            try:
                cleaned = supervisor._phase(cleanup, set(), time.monotonic()+supervisor.CLEANUP_SECONDS).get('removed') is True
            except (OSError, ValueError, TypeError, supervisor._Blocked, cgroup.CgroupUnavailable):
                cleaned = False
        if group is not None:
            base['launcher_cleanup_status'] = 'group_removed' if cleaned else 'unconfirmed'
        if pid is not None and pid > 0:
            try:
                supervisor._stop_and_reap(pid, pidfd)
                base['runtime_reaped'] = True
            except (OSError, supervisor._Blocked):
                error = 'launcher_reap_unconfirmed'
        for fd in [incoming, outgoing, pidfd, *descriptors]:
            if fd is not None:
                os.close(fd)
    if group is not None and not cleaned:
        error = 'launcher_cleanup_unconfirmed'
    if error is not None:
        return {**base, 'error': error}
    if result is None:
        return {**base, 'error': 'launcher_no_observation'}
    return {**result, **base, 'status': result['status'], 'output_text': result['output_text'],
            'error': result.get('error')}
