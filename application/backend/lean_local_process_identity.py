"""Linux process executable snapshot: no process launch, network or attestation.

The trusted caller selects a supervised PID in the current PID namespace,
with a trusted procfs mount and independently trusted runtime digest.
A pidfd detects exit/PID reuse during inspection; repeated executable
snapshots detect observable replacement, not every intervening exec or
writes after return. This is not a version check or an isolation proof.
"""
from __future__ import annotations

import math
import os
import select
import sys
import time
from contextlib import ExitStack

from backend import lean_local_artifact as artifact
from backend import lean_local_runtime as runtime
from backend import lean_local_runtime_binary as binary

VERSION = "0.1.0"


def supported():
    return (sys.platform == "linux" and hasattr(os, "pidfd_open")
            and hasattr(select, "poll") and os.open in os.supports_dir_fd
            and all(hasattr(os, x) for x in
                    ("O_DIRECTORY", "O_NOFOLLOW", "O_CLOEXEC", "O_NONBLOCK")))


def _exited(pidfd):
    poller = select.poll()
    poller.register(pidfd, select.POLLIN | select.POLLHUP | select.POLLERR)
    return bool(poller.poll(0))


def _open_exe(directory):
    # /proc/PID/exe is deliberately a kernel magic link, not an arbitrary path.
    return os.open("exe", os.O_RDONLY | os.O_CLOEXEC | os.O_NONBLOCK,
                   dir_fd=directory)


def verify_process_executable(raw_profile: bytes | None, *, pid: int,
                              expected_runtime_sha256: str,
                              outer_deadline: float | None = None) -> dict:
    """Hash the live process executable and recheck its observable identity.

    Only Linux pidfd/procfs is supported. A successful result binds the
    observed executable bytes to the supplied pin, not the process arguments,
    loaded libraries, version, model, license, limits or network namespace.
    The cooperative deadline cannot interrupt blocked OS operations.
    """
    base = {"schema_version": 1, "verifier_version": VERSION,
            "status": "blocked", "profile_sha256": None,
            "process_executable_sha256": None, "process_executable_bytes": None,
            "process_executable_file_identity": None,
            "process_executable_snapshot_verified": False,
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
    if type(pid) is not int or not 1 <= pid <= 2**31 - 1:
        return reject("invalid_process_id")
    if not supported():
        return reject("process_platform_unsupported")

    deadline = time.monotonic() + checked["profile"]["limits"]["timeout_seconds"]
    if outer_deadline is not None:
        if type(outer_deadline) not in (int, float):
            return reject("invalid_deadline")
        try:
            if not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except (ValueError, OverflowError):
            return reject("invalid_deadline")
        deadline = min(deadline, outer_deadline)
    if time.monotonic() >= deadline:
        return reject("process_snapshot_timeout")
    try:
        with ExitStack() as stack:
            pidfd = os.pidfd_open(pid, 0)
            stack.callback(os.close, pidfd)
            if _exited(pidfd):
                return reject("process_exited")
            if time.monotonic() >= deadline:
                return reject("process_snapshot_timeout")
            directory = os.open("/proc/" + str(pid),
                                os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
                                | os.O_CLOEXEC)
            stack.callback(os.close, directory)
            if time.monotonic() >= deadline:
                return reject("process_snapshot_timeout")
            fd = _open_exe(directory)
            stack.callback(os.close, fd)
            before = artifact._snapshot(os.fstat(fd))
            if _exited(pidfd):
                return reject("process_exited")
            if time.monotonic() >= deadline:
                return reject("process_snapshot_timeout")
            result = binary.verify_runtime_binary(
                raw_profile, fd, expected_runtime_sha256=expected_runtime_sha256,
                outer_deadline=deadline)
            if result.get("error") == "runtime_binary_timeout":
                return reject("process_snapshot_timeout")
            if result["status"] != "runtime_binary_integrity_verified":
                return reject(result["error"])
            if _exited(pidfd):
                return reject("process_exited")
            if time.monotonic() >= deadline:
                return reject("process_snapshot_timeout")
            again = _open_exe(directory)
            stack.callback(os.close, again)
            if (artifact._snapshot(os.fstat(fd)) != before
                    or artifact._snapshot(os.fstat(again)) != before):
                return reject("process_executable_changed")
            if _exited(pidfd):
                return reject("process_exited")
            if time.monotonic() >= deadline:
                return reject("process_snapshot_timeout")
        if time.monotonic() >= deadline:
            return reject("process_snapshot_timeout")
    except (OSError, ValueError, OverflowError):
        return reject("process_snapshot_io_error")

    return {**base, "status": "process_executable_snapshot_verified",
            "process_executable_snapshot_verified": True,
            "process_executable_sha256": result["runtime_binary_sha256"],
            "process_executable_bytes": result["runtime_binary_bytes"],
            "process_executable_file_identity": before,
            "error": "runtime_attestation_required"}
