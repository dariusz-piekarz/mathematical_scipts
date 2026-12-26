"""Bracket one authorized exchange with mandatory local snapshot checks.

Internal integration seam, not a process launcher or authorization gate.
Only a trusted supervisor may supply the socket, PID, paths, descriptors and
pins. It must enforce hard termination, immutable host storage, library/IPC/
device restrictions, model loading and required independent approval. These
samples cannot prove continuous containment or the model actually loaded.
No application adapter calls this module.
"""
from __future__ import annotations

import hashlib
import math
import os
from pathlib import Path
import socket
import stat
import time
from contextlib import ExitStack

from backend import lean_cgroup as cgroup
from backend import lean_local_artifact as artifact
from backend import lean_local_inference_protocol as protocol
from backend import lean_local_inference_transport as wire
from backend import lean_local_network_namespace as network
from backend import lean_local_process_identity as identity
from backend import lean_local_runtime as runtime
from backend import lean_local_runtime_maps as maps
from backend import lean_local_store as store
from backend import lean_local_tcp_peer as peer

MAX_SOURCE_BYTES = 2 * 1024**2
MAX_WORKERS = 8


class _Blocked(Exception):
    pass


def _library_pins(pins):
    if (type(pins) is not dict or not 1 <= len(pins) <= maps.MAX_FILES
            or any(not maps._canonical_path(path) or not runtime._match(runtime._SHA, digest)
                   for path, digest in pins.items())):
        raise _Blocked('mapping_dependency_pins_invalid')
    return dict(pins)


def _worker_specs(pins, leader):
    """Copy trusted per-PID executable and library pins before any I/O."""
    if pins is None:
        return {}
    if type(pins) is not dict or len(pins) > MAX_WORKERS:
        raise _Blocked('worker_pins_invalid')
    copied = {}
    for pid, spec in pins.items():
        if (type(pid) is not int or not 1 <= pid <= 2**31 - 1 or pid == leader
                or type(spec) is not dict or set(spec) != {'runtime_sha256', 'dependency_pins'}
                or not runtime._match(runtime._SHA, spec['runtime_sha256'])):
            raise _Blocked('worker_pins_invalid')
        copied[pid] = (spec['runtime_sha256'], _library_pins(spec['dependency_pins']))
    return copied


def _members(memory, pid):
    members = memory.get('member_pids')
    if (type(members) is not tuple or not 1 <= len(members) <= cgroup.MAX_OBSERVED_PROCESSES
            or any(type(member) is not int or not 1 <= member <= 2**31 - 1 for member in members)
            or tuple(sorted(set(members))) != members or pid not in members
            or type(memory.get('member_count')) is not int or memory['member_count'] != len(members)):
        raise _Blocked('group_members_snapshot_required')
    return members


def _library_snapshot(libraries):
    if (libraries.get('mappings_snapshot_observed') is not True
            or not runtime._match(runtime._SHA, libraries.get('snapshot_sha256'))
            or type(libraries.get('verified_file_count')) is not int
            or not 1 <= libraries['verified_file_count'] <= maps.MAX_FILES
            or type(libraries.get('verified_bytes')) is not int
            or not 1 <= libraries['verified_bytes'] <= maps.MAX_TOTAL_BYTES):
        raise _Blocked('mapping_snapshot_required')
    return (libraries['snapshot_sha256'], libraries['verified_file_count'], libraries['verified_bytes'])


def _task_snapshot(memory, expected):
    if (type(memory.get('task_limit')) is not int or memory['task_limit'] != expected
            or type(memory.get('task_count')) is not int
            or not memory['member_count'] <= memory['task_count'] <= expected):
        raise _Blocked('task_limit_snapshot_required')


def _source_snapshot(path: Path, expected_sha256: str, deadline: float) -> tuple:
    """No-follow traversal, bounded hashing and recheck of all held names."""
    if (not isinstance(path, Path) or path.anchor != '/' or len(str(path)) > 4096
            or '..' in path.parts or not 2 <= len(path.parts) <= 128
            or not runtime._match(runtime._SHA, expected_sha256)):
        raise _Blocked('source_binding_invalid')

    def timely():
        if time.monotonic() >= deadline:
            raise _Blocked('inference_observation_timeout')

    with ExitStack() as stack:
        timely()
        current = os.open('/', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
        stack.callback(os.close, current)
        directories = []
        for component in path.parts[1:-1]:
            timely()
            child = os.open(component, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
                            | os.O_CLOEXEC, dir_fd=current)
            stack.callback(os.close, child)
            directories.append((current, component, child))
            current = child
        timely()
        before = os.stat(path.name, dir_fd=current, follow_symlinks=False)
        if (not stat.S_ISREG(before.st_mode) or before.st_nlink != 1
                or not 1 <= before.st_size <= MAX_SOURCE_BYTES):
            raise _Blocked('source_file_invalid')
        fd = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
                     | os.O_CLOEXEC, dir_fd=current)
        stack.callback(os.close, fd)
        snapshot = artifact._snapshot(before)
        if artifact._snapshot(os.fstat(fd)) != snapshot:
            raise _Blocked('source_changed')
        digest = hashlib.sha256()
        count = 0
        while True:
            timely()
            chunk = os.read(fd, min(65536, MAX_SOURCE_BYTES + 1 - count))
            if not chunk:
                break
            count += len(chunk)
            if count > MAX_SOURCE_BYTES:
                raise _Blocked('source_too_large')
            digest.update(chunk)
        if count != before.st_size or digest.hexdigest() != expected_sha256:
            raise _Blocked('source_digest_changed')
        if (artifact._snapshot(os.fstat(fd)) != snapshot
                or artifact._snapshot(os.stat(path.name, dir_fd=current,
                                              follow_symlinks=False)) != snapshot):
            raise _Blocked('source_changed')
        for parent, name, held in directories:
            timely()
            live, opened = os.stat(name, dir_fd=parent, follow_symlinks=False), os.fstat(held)
            if not stat.S_ISDIR(live.st_mode) or (live.st_dev, live.st_ino) != (opened.st_dev, opened.st_ino):
                raise _Blocked('source_directory_changed')
        timely()
        return snapshot


def observe_response(raw_profile: bytes, connection: socket.socket, *, pid: int,
                     expected_runtime_sha256: str, expected_manifest_sha256: str,
                     model_root_fd: int, models_path: str,
                     host_netns_fd: int, runtime_netns_fd: int,
                     memory_group_path: Path, source_bindings: tuple,
                     model_input: str, expected_profile_sha256: str,
                     expected_input_sha256: str,
                     dependency_pins: dict | None = None,
                     worker_pins: dict | None = None,
                     expected_task_limit: int | None = None,
                     outer_deadline: float | None = None) -> dict:
    """Consume one socket; publish text only after matching post-checks.

    source_bindings is a tuple of (absolute canonical Path, whole-file SHA).
    The supervisor must derive it and input pins from the same fresh prepared
    request, never from model output or arbitrary browser fields. Borrowed
    directory/namespace descriptors are duplicated and remain caller-owned.
    A pidfd holds process identity across checks; TCP ownership is sampled
    only before sending, because the transport requires EOF afterward.
    dependency_pins is a mandatory independently trusted path/SHA256 allowlist.
    It is copied before observation and cannot be learned from the HTTP peer.
    worker_pins maps every other group PID to its trusted runtime_sha256 and
    dependency_pins. Missing pins allow only a leader-only group, never unknown
    workers. All pidfds remain held across HTTP. This is not an ancestry proof.
    expected_task_limit is the mandatory supervisor-selected pids.max, including
    threads. Observed task counts may vary, while the cap must match throughout.
    """
    base = {'status': 'blocked', 'output_text': None, 'exchange_attempted': False,
            'snapshots_match': False, 'peer_process_bound': False,
            'execution_allowed': False, 'certificate': False}
    if type(connection) is not socket.socket:
        return {**base, 'error': 'inference_socket_required'}
    started = time.monotonic()
    try:
        with ExitStack() as stack:
            stack.callback(connection.close)
            if not identity.supported():
                raise _Blocked('process_platform_unsupported')
            checked = runtime.validate_profile(raw_profile)
            if checked['status'] != 'profile_validated':
                raise _Blocked('profile_invalid')
            if type(pid) is not int or not 1 <= pid <= 2**31 - 1:
                raise _Blocked('invalid_process_id')
            if not runtime._match(runtime._SHA, expected_runtime_sha256):
                raise _Blocked('runtime_digest_required')
            pins = _library_pins(dependency_pins)
            workers = _worker_specs(worker_pins, pid)
            if (type(expected_task_limit) is not int or not 1 <= expected_task_limit <= cgroup.MAX_GROUP_TASKS):
                raise _Blocked('task_limit_required')
            if (type(source_bindings) is not tuple or not 1 <= len(source_bindings) <= 16
                    or any(type(pair) is not tuple or len(pair) != 2 for pair in source_bindings)
                    or any(not isinstance(pair[0], Path) for pair in source_bindings)
                    or len({str(pair[0]) for pair in source_bindings}) != len(source_bindings)):
                raise _Blocked('source_bindings_required')
            deadline = started + checked['profile']['limits']['timeout_seconds']
            if outer_deadline is not None:
                if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                    raise _Blocked('invalid_deadline')
                deadline = min(deadline, outer_deadline)

            def timely():
                if time.monotonic() >= deadline:
                    raise _Blocked('inference_observation_timeout')

            timely()
            protocol.prepare_body(raw_profile, model_input,
                                  expected_profile_sha256=expected_profile_sha256,
                                  expected_input_sha256=expected_input_sha256)
            timely()
            pidfd = os.pidfd_open(pid, 0)
            stack.callback(os.close, pidfd)
            worker_fds = {}
            for worker in sorted(workers):
                timely()
                if identity._exited(pidfd):
                    raise _Blocked('process_exited')
                held = os.pidfd_open(worker, 0)
                stack.callback(os.close, held)
                worker_fds[worker] = held
            descriptors = []
            for fd in (model_root_fd, host_netns_fd, runtime_netns_fd):
                timely()
                if type(fd) is not int or fd < 0:
                    raise _Blocked('observation_descriptor_required')
                held = os.dup(fd)
                stack.callback(os.close, held)
                descriptors.append(held)
            root, host, target = descriptors

            def guard():
                timely()
                if identity._exited(pidfd):
                    raise _Blocked('process_exited')
                for held in worker_fds.values():
                    if identity._exited(held):
                        raise _Blocked('worker_exited')

            def require(result, status):
                guard()
                if result.get('status') != status:
                    raise _Blocked(result.get('error') or 'observation_failed')
                return result

            def snapshot():
                guard()
                sources = tuple(_source_snapshot(path, digest, deadline)
                                for path, digest in source_bindings)
                guard()
                process = require(identity.verify_process_executable(
                    raw_profile, pid=pid, expected_runtime_sha256=expected_runtime_sha256,
                    outer_deadline=deadline), 'process_executable_snapshot_verified')
                libraries = require(maps.observe_executable_maps(
                    raw_profile, pid=pid, dependency_pins=dict(pins),
                    outer_deadline=deadline), 'executable_maps_snapshot_observed')
                library_key = _library_snapshot(libraries)
                namespace = require(network.observe_network_namespace(
                    raw_profile, pid=pid, host_netns_fd=host, runtime_netns_fd=target,
                    outer_deadline=deadline), 'network_namespace_snapshot_observed')
                memory = require(cgroup.observe_process_memory_group(
                    pid, memory_group_path, checked['profile']['limits']['ram_mib'],
                    cpu_equivalents=checked['profile']['limits']['cpu_threads'],
                    task_limit=expected_task_limit,
                    outer_deadline=deadline), 'memory_group_snapshot_observed')
                members = _members(memory, pid)
                _task_snapshot(memory, expected_task_limit)
                if members != tuple(sorted((pid, *workers))):
                    raise _Blocked('worker_inventory_mismatch')
                worker_keys = []
                for worker in sorted(workers):
                    guard()
                    executable_pin, dependencies = workers[worker]
                    executable = require(identity.verify_process_executable(
                        raw_profile, pid=worker, expected_runtime_sha256=executable_pin,
                        outer_deadline=deadline), 'process_executable_snapshot_verified')
                    if (executable.get('process_executable_snapshot_verified') is not True
                            or executable.get('process_executable_sha256') != executable_pin
                            or type(executable.get('process_executable_bytes')) is not int
                            or not 1 <= executable['process_executable_bytes'] <= 512 * 1024**2
                            or type(executable.get('process_executable_file_identity')) is not tuple
                            or len(executable['process_executable_file_identity']) != 6):
                        raise _Blocked('worker_executable_snapshot_required')
                    worker_libraries = require(maps.observe_executable_maps(
                        raw_profile, pid=worker, dependency_pins=dict(dependencies),
                        outer_deadline=deadline), 'executable_maps_snapshot_observed')
                    worker_library_key = _library_snapshot(worker_libraries)
                    worker_namespace = require(network.observe_network_namespace(
                        raw_profile, pid=worker, host_netns_fd=host, runtime_netns_fd=target,
                        outer_deadline=deadline), 'network_namespace_snapshot_observed')
                    worker_memory = require(cgroup.observe_process_memory_group(
                        worker, memory_group_path, checked['profile']['limits']['ram_mib'],
                        cpu_equivalents=checked['profile']['limits']['cpu_threads'],
                        task_limit=expected_task_limit,
                        outer_deadline=deadline), 'memory_group_snapshot_observed')
                    worker_members = _members(worker_memory, worker)
                    _task_snapshot(worker_memory, expected_task_limit)
                    if (worker_namespace.get('network_namespace_identity') != namespace['network_namespace_identity']
                            or worker_members != members
                            or any(worker_memory.get(field) != memory[field] for field in
                                   ('memory_group_identity', 'memory_limit_bytes', 'cpu_quota_us', 'cpu_period_us'))):
                        raise _Blocked('worker_context_mismatch')
                    worker_keys.append((worker, executable['process_executable_sha256'],
                                        executable['process_executable_bytes'],
                                        executable['process_executable_file_identity'], worker_library_key))
                artifacts = require(store.verify_store(
                    raw_profile, root_fd=root, models_path=models_path, require_read_only=True,
                    expected_manifest_sha256=expected_manifest_sha256,
                    outer_deadline=deadline), 'store_snapshot_verified')
                if (artifacts.get('store_read_only_observed') is not True
                        or artifacts.get('store_launch_path_observed') is not True):
                    raise _Blocked('store_binding_required')
                return (sources, process['process_executable_sha256'],
                        process['process_executable_bytes'], process['process_executable_file_identity'],
                        namespace['network_namespace_identity'], memory['memory_group_identity'],
                        memory['memory_limit_bytes'], memory['cpu_quota_us'], memory['cpu_period_us'],
                        artifacts['manifest_sha256'], artifacts['verified_blob_count'],
                        artifacts['verified_bytes'], artifact._snapshot(os.fstat(root)),
                        *library_key, members, tuple(worker_keys), memory['task_limit'])

            before = snapshot()
            descriptor = require(peer.observe_tcp_peer(raw_profile, connection, pid=pid,
                                                       outer_deadline=deadline),
                                 'peer_descriptor_snapshot_observed')
            guard()
            if tuple(_source_snapshot(path, digest, deadline)
                     for path, digest in source_bindings) != before[0]:
                raise _Blocked('source_changed_before_exchange')
            guard()
            base['exchange_attempted'] = True
            received = wire.exchange_connected_response(
                raw_profile, connection, model_input=model_input,
                expected_profile_sha256=expected_profile_sha256,
                expected_input_sha256=expected_input_sha256, outer_deadline=deadline)
            guard()
            if received.get('status') != 'untrusted_text_received':
                raise _Blocked(received.get('error') or 'inference_reply_rejected')
            if snapshot() != before:
                raise _Blocked('inference_snapshots_changed')
            if tuple(_source_snapshot(path, digest, deadline)
                     for path, digest in source_bindings) != before[0]:
                raise _Blocked('source_changed_after_exchange')
            guard()
        timely()
        return {**base, **received, 'status': 'untrusted_text_with_snapshots',
                'snapshots_match': True, 'peer_socket_inode': descriptor['peer_socket_inode'],
                'peer_process_bound': False, 'execution_allowed': False,
                'certificate': False, 'error': None}
    except _Blocked as exc:
        return {**base, 'error': str(exc)}
    except (OSError, ValueError, OverflowError):
        return {**base, 'error': 'inference_observation_io_or_input_error'}
