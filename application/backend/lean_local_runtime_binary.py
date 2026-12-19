"""Bounded integrity check of a separately pinned local runtime binary.

This checks bytes of a trusted caller-owned binary descriptor, not the
identity/version of a running process, authenticity, licensing or isolation.
It does not open a path, invoke a program, use HTTP or authorize inference.
"""
from __future__ import annotations

import errno
import hashlib
import hmac
import math
import os
import stat
import sys
import time

if os.name == "posix":
    import fcntl

from backend import lean_local_artifact as artifact
from backend import lean_local_runtime as runtime

VERSION = "0.1.0"
MAX_BINARY_BYTES = 512 * 1024**2


def verify_runtime_binary(raw_profile: bytes | None, fd: int, *,
                          expected_runtime_sha256: str,
                          max_bytes: int = MAX_BINARY_BYTES,
                          outer_deadline: float | None = None) -> dict:
    """Hash a regular file from offset zero; caller retains descriptor.

    The caller must supply a trusted, read-only binary descriptor under
    exclusive control and an independently trusted digest. On POSIX, the
    descriptor access mode is checked; on Windows it remains a caller precondition.
    An outer monotonic deadline may shorten, but never extend, the profile
    deadline. Neither can interrupt blocked OS reads. No post-return immutability.
    """
    base = {"schema_version": 1, "verifier_version": VERSION,
            "status": "blocked", "profile_sha256": None,
            "runtime_binary_sha256": None, "runtime_binary_bytes": None,
            "runtime_binary_integrity_verified": False,
            "runtime_verified": False, "runtime_version_verified": False,
            "model_verified": False, "license_verified": False,
            "limits_enforced": False, "offline_verified": False,
            "transport_available": False, "available": False,
            "model_called": False, "automatic_fallback": False,
            "external_transfer_allowed": False, "external_cost_minor_units": 0,
            "execution_allowed": False, "certificate": False}

    def reject(error):
        return {**base, "error": error}

    checked = runtime.validate_profile(raw_profile)
    if checked["status"] != "profile_validated":
        return reject("profile_invalid")
    base["profile_sha256"] = checked["profile_sha256"]
    if not runtime._match(runtime._SHA, expected_runtime_sha256):
        return reject("runtime_digest_required")
    if type(fd) is not int or fd < 0:
        return reject("invalid_descriptor")
    if type(max_bytes) is not int or not 1 <= max_bytes <= MAX_BINARY_BYTES:
        return reject("invalid_binary_limit")
    deadline = time.monotonic() + checked["profile"]["limits"]["timeout_seconds"]
    if outer_deadline is not None:
        if type(outer_deadline) not in (int, float):
            return reject("invalid_deadline")
        try:
            if not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except OverflowError:
            return reject("invalid_deadline")
        deadline = min(deadline, outer_deadline)
    try:
        initial = os.fstat(fd)
        if not stat.S_ISREG(initial.st_mode):
            return reject("not_regular_file")
        if os.name == "posix":
            access = fcntl.fcntl(fd, fcntl.F_GETFL) & os.O_ACCMODE
            if access != os.O_RDONLY:
                return reject("descriptor_not_read_only")
        if not 1 <= initial.st_size <= max_bytes:
            return reject("binary_size_out_of_bounds")
        if os.lseek(fd, 0, os.SEEK_CUR) != 0:
            return reject("descriptor_not_at_start")
        digest = hashlib.sha256()
        remaining = initial.st_size
        while remaining:
            if time.monotonic() >= deadline:
                return reject("runtime_binary_timeout")
            chunk = os.read(fd, min(artifact.CHUNK_BYTES, remaining))
            if not chunk:
                return reject("runtime_binary_truncated")
            remaining -= len(chunk)
            digest.update(chunk)
        if time.monotonic() >= deadline:
            return reject("runtime_binary_timeout")
        if os.read(fd, 1):
            return reject("runtime_binary_changed")
        final = os.fstat(fd)
        offset = os.lseek(fd, 0, os.SEEK_CUR)
        if time.monotonic() >= deadline:
            return reject("runtime_binary_timeout")
        if artifact._snapshot(initial) != artifact._snapshot(final) or offset != initial.st_size:
            return reject("runtime_binary_changed")
    except (OSError, ValueError, OverflowError):
        return reject("runtime_binary_io_error")

    actual = digest.hexdigest()
    if not hmac.compare_digest(actual, expected_runtime_sha256):
        return reject("runtime_binary_digest_mismatch")
    return {**base, "status": "runtime_binary_integrity_verified",
            "runtime_binary_sha256": actual, "runtime_binary_bytes": initial.st_size,
            "runtime_binary_integrity_verified": True,
            "error": "runtime_attestation_required"}


def _exec_descriptor_error():
    """Inspect a single-threaded Linux child immediately before exec.

    listdir temporarily opens its own descriptor, which has already closed
    when fstat runs. No other thread or signal handler may mutate descriptors.
    This is not a general IPC or filesystem isolation guarantee.
    """
    names = os.listdir("/proc/self/fd")
    if len(names) > 4096 or any(not x.isascii() or not x.isdecimal() for x in names):
        return "runtime_exec_descriptor_inventory_invalid"
    for name in sorted(names, key=int):
        number = int(name)
        try:
            info = os.fstat(number)
        except OSError as exc:
            if number >= 3 and exc.errno == errno.EBADF:
                continue
            raise
        if stat.S_ISSOCK(info.st_mode):
            return "runtime_exec_socket_descriptor"
        if number >= 3 and os.get_inheritable(number):
            return "runtime_exec_inheritable_descriptor"
    for number in (0, 1, 2):
        try:
            os.fstat(number)
        except OSError:
            return "runtime_exec_stdio_invalid"
    return None


def _exec_identity_safe(status: bytes, uid: int, gid: int) -> bool:
    """Require dropped saved/filesystem IDs and groups in bounded procfs data.

    This is a snapshot for a trusted single-threaded child, not continuous
    isolation. All four IDs must match the caller's non-root real identity.
    """
    if len(status) > 65536 or uid <= 0 or gid <= 0:
        return False
    wanted = {b"Uid", b"Gid", b"Groups", b"CapInh", b"CapPrm", b"CapEff",
              b"CapBnd", b"CapAmb", b"NoNewPrivs", b"Threads"}
    fields = {}
    for line in status.splitlines():
        key, sep, value = line.partition(b":")
        if sep and key in wanted:
            if key in fields:
                return False
            fields[key] = value.split()
    return (
        set(fields) == wanted
        and fields[b"Uid"] == [str(uid).encode("ascii")] * 4
        and fields[b"Gid"] == [str(gid).encode("ascii")] * 4
        and fields[b"Groups"] == []
        and fields[b"NoNewPrivs"] == [b"1"]
        and fields[b"Threads"] == [b"1"]
        and all(fields[key] == [b"0000000000000000"]
                for key in (b"CapInh", b"CapPrm", b"CapEff", b"CapBnd", b"CapAmb"))
    )


def exec_pinned_ollama(raw_profile: bytes | None, fd: int, *,
                       expected_runtime_sha256: str, executable: str,
                       models: str, private_home: str,
                       host_netns_fd: int, runtime_netns_fd: int,
                       memory_group_path, outer_deadline: float | None = None,
                       model_root_fd: int | None = None,
                       expected_manifest_sha256: str | None = None,
                       expected_task_limit: int | None = None) -> dict:
    """Internal Linux exec primitive, never an API/GUI entry point.

    Call only in a dedicated, trusted single-threaded supervisor child,
    after OS isolation, descriptor cleanup and filesystem/store preparation.
    Caller must prevent hostile writers and verify libraries and store.
    On success execve replaces the child; failure returns blocked evidence.
    No inference authorization or offline attestation is granted here.
    For a prepared model store supply both model_root_fd and its independent
    manifest pin: the exact OLLAMA_MODELS path and its contents are sampled
    under the same deadline before exec. Omitting both retains the version
    smoke primitive; it supplies no model-store evidence or authorization.
    All exec variants require the supervisor's explicit pids.max. The same
    group's task cap is sampled initially and again immediately before exec.
    """
    from backend import lean_cgroup as cgroup
    from backend import lean_local_network_namespace as network
    checked = runtime.build_ollama_launch_plan(
        raw_profile, executable=executable, models=models, private_home=private_home)
    base = {**checked, "status": "blocked", "launch_plan": None,
            "launch_plan_prepared": False, "runtime_binary_integrity_verified": False}

    def reject(error):
        return {**base, "error": error}

    if checked["status"] != "launch_plan_prepared":
        return reject(checked["error"])
    if sys.platform != "linux" or os.execve not in os.supports_fd:
        return reject("descriptor_exec_unsupported")
    if type(fd) is not int or fd < 3:
        return reject("invalid_descriptor")
    if (model_root_fd is None) != (expected_manifest_sha256 is None):
        return reject("runtime_exec_store_binding_required")
    if model_root_fd is not None and (type(model_root_fd) is not int or model_root_fd < 3):
        return reject("invalid_root_descriptor")
    if (type(expected_task_limit) is not int or not 1 <= expected_task_limit <= cgroup.MAX_GROUP_TASKS):
        return reject("runtime_exec_task_limit_required")
    plan = checked["launch_plan"]
    request = plan["resource_request"]
    deadline = time.monotonic() + request["timeout_seconds"]
    if outer_deadline is not None:
        try:
            if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except (ValueError, OverflowError):
            return reject("invalid_deadline")
        deadline = min(deadline, outer_deadline)
    try:
        if time.monotonic() >= deadline:
            return reject("runtime_exec_timeout")
        if os.getuid() == 0 or os.getuid() != os.geteuid() or os.getgid() != os.getegid():
            return reject("runtime_exec_identity_unsafe")
        with open("/proc/self/status", "rb") as stream:
            status = stream.read(65537)
        if not _exec_identity_safe(status, os.getuid(), os.getgid()):
            return reject("runtime_exec_identity_unsafe")
        ns = network.observe_network_namespace(
            raw_profile, pid=os.getpid(), host_netns_fd=host_netns_fd,
            runtime_netns_fd=runtime_netns_fd, outer_deadline=deadline)
        if ns["status"] != "network_namespace_snapshot_observed":
            return reject(ns["error"])
        def observe_group():
            return cgroup.observe_process_memory_group(
                os.getpid(), memory_group_path, request["ram_mib"],
                cpu_equivalents=request["cpu_equivalents"], task_limit=expected_task_limit,
                outer_deadline=deadline)

        def task_snapshot_observed(result):
            key = result.get("memory_group_identity")
            return (result.get("memory_group_snapshot_observed") is True
                    and type(key) is tuple and len(key) == 2
                    and all(type(value) is int and value > 0 for value in key)
                    and type(result.get("task_limit")) is int
                    and result["task_limit"] == expected_task_limit
                    and type(result.get("task_count")) is int
                    and 1 <= result["task_count"] <= expected_task_limit)

        mem = observe_group()
        if mem.get("status") != "memory_group_snapshot_observed":
            return reject(mem.get("error") or "runtime_exec_group_unobserved")
        if not task_snapshot_observed(mem):
            return reject("runtime_exec_task_limit_unbound")
        initial = os.fstat(fd)
        if (not stat.S_ISREG(initial.st_mode) or initial.st_mode & (stat.S_ISUID | stat.S_ISGID)
                or not initial.st_mode & 0o111):
            return reject("runtime_exec_file_unsafe")
        if os.pread(fd, 4, 0) != b"\x7fELF":
            return reject("runtime_exec_not_elf")
        verified = verify_runtime_binary(
            raw_profile, fd, expected_runtime_sha256=expected_runtime_sha256,
            outer_deadline=deadline)
        if verified["status"] != "runtime_binary_integrity_verified":
            return reject(verified["error"])
        if (artifact._snapshot(os.fstat(fd)) != artifact._snapshot(initial)
                or artifact._snapshot(os.stat(executable, follow_symlinks=False))
                != artifact._snapshot(initial)):
            return reject("runtime_exec_file_changed")
        # Child must already have the private working directory and all
        # non-stdio descriptors marked close-on-exec (including fd).
        if os.getcwd() != private_home:
            return reject("runtime_exec_cwd_mismatch")
        if model_root_fd is not None:
            from backend import lean_local_store as store
            verified_store = store.verify_store(
                raw_profile, root_fd=model_root_fd, models_path=plan["env"]["OLLAMA_MODELS"],
                expected_manifest_sha256=expected_manifest_sha256, outer_deadline=deadline,
                require_read_only=True)
            if (verified_store["status"] != "store_snapshot_verified"
                    or not verified_store.get("store_launch_path_observed")
                    or not verified_store.get("store_read_only_observed")):
                return reject(verified_store.get("error", "runtime_exec_store_unbound"))
            if (artifact._snapshot(os.fstat(fd)) != artifact._snapshot(initial)
                    or artifact._snapshot(os.stat(executable, follow_symlinks=False))
                    != artifact._snapshot(initial)):
                return reject("runtime_exec_file_changed")
        descriptor_error = _exec_descriptor_error()
        if descriptor_error:
            return reject(descriptor_error)
        current_group = observe_group()
        if current_group.get("status") != "memory_group_snapshot_observed":
            return reject(current_group.get("error") or "runtime_exec_group_unobserved")
        if not task_snapshot_observed(current_group):
            return reject("runtime_exec_task_limit_unbound")
        if current_group["memory_group_identity"] != mem["memory_group_identity"]:
            return reject("runtime_exec_group_changed")
        if time.monotonic() >= deadline:
            return reject("runtime_exec_timeout")
        os.execve(fd, plan["argv"], plan["env"])
    except (OSError, ValueError, OverflowError, TypeError):
        return reject("runtime_exec_io_error")
    return reject("runtime_exec_unexpected_return")
