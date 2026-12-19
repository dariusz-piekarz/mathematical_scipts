"""Read-only Linux executable-map snapshots against trusted prelaunch pins.

Internal supervisor primitive, not a launcher or authorization gate. The caller
must trust procfs, the selected process and pins, prevent hostile host writers,
and enforce hard deadlines externally. Samples do not attest publisher identity,
resident memory, descendants, continuous containment, or loaded model weights.
The internal inference observer requires these samples before and after HTTP;
no application adapter calls this module or authorizes execution from its result.
"""
from __future__ import annotations

from contextlib import ExitStack
import hashlib
import json
import math
import os
from pathlib import PurePosixPath
import re
import stat
import time

from backend import lean_local_artifact as artifact
from backend import lean_local_process_identity as identity
from backend import lean_local_runtime as runtime
from backend import lean_local_runtime_binary as binary

MAX_MAP_BYTES = 1024**2
MAX_MAP_ROWS = 4096
MAX_FILES = 128
MAX_TOTAL_BYTES = 128 * 1024**2
_ROW = re.compile(rb'([0-9a-f]{1,16})-([0-9a-f]{1,16}) ([r-][w-][x-][ps]) '
                  rb'([0-9a-f]{1,16}) ([0-9a-f]{1,8}):([0-9a-f]{1,8}) ([0-9]{1,20})(?: +(.*))?')


def _canonical_path(path):
    return (type(path) is str and 1 < len(path) <= 4096 and PurePosixPath(path).anchor == '/'
            and len(PurePosixPath(path).parts) <= 128 and '..' not in PurePosixPath(path).parts
            and PurePosixPath(path).as_posix() == path and '\\' not in path
            and not path.endswith(' (deleted)')
            and not any(ord(c) < 32 or ord(c) == 127 for c in path))


def _parse_maps(raw):
    """Strict bounded subset of procfs maps; escaped filenames are unsupported."""
    if type(raw) is not bytes or not 1 <= len(raw) <= MAX_MAP_BYTES:
        raise ValueError('mapping_inventory_size_invalid')
    rows = raw.splitlines()
    if len(rows) > MAX_MAP_ROWS:
        raise ValueError('mapping_inventory_too_many_rows')
    entries, files = [], {}
    for row in rows:
        match = _ROW.fullmatch(row)
        if match is None:
            raise ValueError('mapping_inventory_malformed')
        start, end = int(match[1], 16), int(match[2], 16)
        permissions, offset = match[3], int(match[4], 16)
        key = int(match[5], 16), int(match[6], 16), int(match[7])
        if start >= end or key[2] > 2**64 - 1:
            raise ValueError('mapping_inventory_malformed')
        if b'x' not in permissions:
            continue
        if b'w' in permissions:
            raise ValueError('mapping_writable_executable')
        name = match[8]
        if name in (b'[vdso]', b'[vsyscall]') and key == (0, 0, 0) and offset == 0:
            entries.append((start, end, permissions.decode('ascii'), offset, key, name.decode('ascii')))
            continue
        path = name.decode('utf-8') if name is not None else ''
        if not _canonical_path(path) or key[2] == 0:
            raise ValueError('mapping_unbacked_executable')
        if path in files and files[path] != key:
            raise ValueError('mapping_conflicting_file_identity')
        files[path] = key
        if len(files) > MAX_FILES:
            raise ValueError('mapping_too_many_files')
        entries.append((start, end, permissions.decode('ascii'), offset, key, path))
    if not files:
        raise ValueError('mapping_files_required')
    return tuple(entries), files


def observe_executable_maps(raw_profile: bytes, *, pid: int, dependency_pins: dict,
                            outer_deadline: float | None = None) -> dict:
    """Hash mapped files through the held process root, requiring read-only mounts.

    Pins must be an independently selected absolute-path/SHA256 allowlist, not
    digests learned from the observed process. Unused pins are not verified.
    Every actual file-backed executable mapping must match a pin and dev/inode.
    The process root, executable maps and held file paths are rechecked. This
    observes backing files, not private dirty pages or all activity between reads.
    """
    base = {'status': 'blocked', 'mappings_snapshot_observed': False,
            'snapshot_sha256': None, 'verified_file_count': 0, 'verified_bytes': 0,
            'execution_allowed': False, 'certificate': False,
            'model_verified': False, 'runtime_verified': False,
            'runtime_version_verified': False, 'license_verified': False,
            'limits_enforced': False, 'offline_verified': False,
            'available': False, 'transport_available': False, 'model_called': False,
            'automatic_fallback': False, 'external_transfer_allowed': False,
            'external_cost_minor_units': 0}
    checked = runtime.validate_profile(raw_profile)
    if checked['status'] != 'profile_validated':
        return {**base, 'error': 'profile_invalid'}
    if type(pid) is not int or not 1 <= pid <= 2**31 - 1:
        return {**base, 'error': 'invalid_process_id'}
    if (type(dependency_pins) is not dict or not 1 <= len(dependency_pins) <= MAX_FILES
            or any(not _canonical_path(p) or not runtime._match(runtime._SHA, h)
                   for p, h in dependency_pins.items())):
        return {**base, 'error': 'mapping_dependency_pins_invalid'}
    pins = dict(dependency_pins)
    if not identity.supported():
        return {**base, 'error': 'mapping_platform_unsupported'}
    try:
        deadline = time.monotonic() + checked['profile']['limits']['timeout_seconds']
        if outer_deadline is not None:
            if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                raise ValueError('mapping_deadline_invalid')
            deadline = min(deadline, outer_deadline)

        with ExitStack() as stack:
            def timely():
                if time.monotonic() >= deadline:
                    raise ValueError('mapping_snapshot_timeout')

            timely()
            pidfd = os.pidfd_open(pid, 0)
            stack.callback(os.close, pidfd)

            def guard():
                timely()
                if identity._exited(pidfd):
                    raise ValueError('process_exited')

            guard()
            proc = os.open('/proc/' + str(pid), os.O_RDONLY | os.O_DIRECTORY
                           | os.O_NOFOLLOW | os.O_CLOEXEC)
            stack.callback(os.close, proc)
            # root is an intentional kernel magic link in the held proc directory.
            root = os.open('root', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC, dir_fd=proc)
            stack.callback(os.close, root)
            root_info = os.fstat(root)

            def read_maps():
                guard()
                fd = os.open('maps', os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
                             | os.O_CLOEXEC, dir_fd=proc)
                with os.fdopen(fd, 'rb') as stream:
                    raw = stream.read(MAX_MAP_BYTES + 1)
                guard()
                return _parse_maps(raw)

            before, files = read_maps()
            if any(path not in pins for path in files):
                raise ValueError('mapping_dependency_unlisted')
            observations, total = [], 0
            for path, key in sorted(files.items()):
                guard()
                with ExitStack() as held:
                    current, directories = root, []
                    parts = PurePosixPath(path).parts[1:]
                    for part in parts[:-1]:
                        guard()
                        child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
                                        | os.O_CLOEXEC, dir_fd=current)
                        held.callback(os.close, child)
                        directories.append((current, part, child))
                        current = child
                    guard()
                    fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
                                 | os.O_CLOEXEC, dir_fd=current)
                    held.callback(os.close, fd)
                    info = os.fstat(fd)
                    if (not stat.S_ISREG(info.st_mode)
                            or (os.major(info.st_dev), os.minor(info.st_dev), info.st_ino) != key):
                        raise ValueError('mapping_file_identity_mismatch')
                    if not os.fstatvfs(fd).f_flag & os.ST_RDONLY:
                        raise ValueError('mapping_mount_not_read_only')
                    if not 1 <= info.st_size <= MAX_TOTAL_BYTES - total:
                        raise ValueError('mapping_hash_budget_exceeded')
                    result = binary.verify_runtime_binary(
                        raw_profile, fd, expected_runtime_sha256=pins[path],
                        max_bytes=min(binary.MAX_BINARY_BYTES, MAX_TOTAL_BYTES - total),
                        outer_deadline=deadline)
                    guard()
                    if result['status'] != 'runtime_binary_integrity_verified':
                        raise ValueError(result.get('error') or 'mapping_file_integrity_failed')
                    snapshot = artifact._snapshot(info)
                    if (artifact._snapshot(os.fstat(fd)) != snapshot
                            or artifact._snapshot(os.stat(parts[-1], dir_fd=current,
                                                          follow_symlinks=False)) != snapshot):
                        raise ValueError('mapping_file_changed')
                    if not os.fstatvfs(fd).f_flag & os.ST_RDONLY:
                        raise ValueError('mapping_mount_not_read_only')
                    for parent, name, directory in directories:
                        guard()
                        live, opened = os.stat(name, dir_fd=parent, follow_symlinks=False), os.fstat(directory)
                        if not stat.S_ISDIR(live.st_mode) or (live.st_dev, live.st_ino) != (opened.st_dev, opened.st_ino):
                            raise ValueError('mapping_directory_changed')
                    total += info.st_size
                    observations.append((path, snapshot, result['runtime_binary_sha256']))
            if read_maps()[0] != before:
                raise ValueError('mapping_inventory_changed')
            guard()
            again = os.open('root', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC, dir_fd=proc)
            stack.callback(os.close, again)
            root_after = os.fstat(again)
            if (root_info.st_dev, root_info.st_ino) != (root_after.st_dev, root_after.st_ino):
                raise ValueError('mapping_process_root_changed')
            guard()
            payload = (pid, checked['profile_sha256'], before, observations,
                       (root_info.st_dev, root_info.st_ino))
            digest = hashlib.sha256(json.dumps(payload, ensure_ascii=True,
                                               separators=(',', ':')).encode('ascii')).hexdigest()
        timely()
        return {**base, 'status': 'executable_maps_snapshot_observed', 'error': None,
                'mappings_snapshot_observed': True, 'snapshot_sha256': digest,
                'verified_file_count': len(files), 'verified_bytes': total}
    except ValueError as exc:
        return {**base, 'error': str(exc)}
    except (OSError, OverflowError, UnicodeError):
        return {**base, 'error': 'mapping_snapshot_io_or_input_error'}
