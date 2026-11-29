"""Observe a supervised Linux process in a pinned, separate network namespace.

Trusted caller supplies the original host and intended runtime namespace fds,
held exclusively and acquired by the supervisor from trusted procfs. This
samples only the leader's namespace, not all threads, descendants, sockets,
interfaces, firewall rules, capabilities or egress. No setns, launch or network.
"""
from __future__ import annotations

import math
import os
import sys
import time
from contextlib import ExitStack

from backend import lean_local_process_identity as identity
from backend import lean_local_runtime as runtime

if sys.platform == "linux":
    import fcntl

# Linux UAPI nsfs.h: NS_GET_NSTYPE = _IO(0xb7, 0x3);
# sched.h: CLONE_NEWNET = 0x40000000.
_NS_GET_NSTYPE = 0xB703
_CLONE_NEWNET = 0x40000000


def _namespace_key(fd):
    if fcntl.ioctl(fd, _NS_GET_NSTYPE) != _CLONE_NEWNET:
        raise ValueError("not a network namespace")
    st = os.fstat(fd)
    return st.st_dev, st.st_ino


def observe_network_namespace(raw_profile: bytes | None, *, pid: int,
                              host_netns_fd: int, runtime_netns_fd: int,
                              outer_deadline: float | None = None) -> dict:
    checked = runtime.validate_profile(raw_profile)
    base = {**checked, "status": "blocked", "profile": None,
            "network_namespace_snapshot_observed": False,
            "network_namespace_identity": None, "offline_verified": False}
    def reject(error):
        return {**base, "error": error}

    if checked["status"] != "profile_validated":
        return reject("profile_invalid")
    if type(pid) is not int or not 1 <= pid <= 2**31 - 1:
        return reject("invalid_process_id")
    if any(type(fd) is not int or not 0 <= fd <= 2**31 - 1
           for fd in (host_netns_fd, runtime_netns_fd)):
        return reject("namespace_descriptor_required")
    if not identity.supported():
        return reject("namespace_platform_unsupported")
    deadline = time.monotonic() + checked["profile"]["limits"]["timeout_seconds"]
    if outer_deadline is not None:
        try:
            if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except (ValueError, OverflowError):
            return reject("invalid_deadline")
        deadline = min(deadline, outer_deadline)
    if time.monotonic() >= deadline:
        return reject("namespace_snapshot_timeout")
    try:
        with ExitStack() as stack:
            # Duplicate caller-owned descriptors and keep both namespaces pinned.
            host = os.dup(host_netns_fd)
            stack.callback(os.close, host)
            target = os.dup(runtime_netns_fd)
            stack.callback(os.close, target)
            try:
                host_key, target_key = _namespace_key(host), _namespace_key(target)
            except (OSError, ValueError):
                return reject("namespace_descriptor_invalid")
            if host_key == target_key:
                return reject("namespace_not_separate")
            if time.monotonic() >= deadline:
                return reject("namespace_snapshot_timeout")
            pidfd = os.pidfd_open(pid, 0)
            stack.callback(os.close, pidfd)

            def guard():
                if identity._exited(pidfd):
                    return "process_exited"
                if time.monotonic() >= deadline:
                    return "namespace_snapshot_timeout"
                return None

            error = guard()
            if error:
                return reject(error)
            directory = os.open("/proc/" + str(pid), os.O_RDONLY | os.O_DIRECTORY
                                | os.O_NOFOLLOW | os.O_CLOEXEC)
            stack.callback(os.close, directory)
            ns = os.open("ns", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
                         | os.O_CLOEXEC, dir_fd=directory)
            stack.callback(os.close, ns)
            for _ in range(2):
                error = guard()
                if error:
                    return reject(error)
                # The final component is the kernel's namespace magic link.
                observed = os.open("net", os.O_RDONLY | os.O_CLOEXEC, dir_fd=ns)
                stack.callback(os.close, observed)
                if _namespace_key(observed) != target_key:
                    return reject("namespace_process_mismatch")
            error = guard()
            if error:
                return reject(error)
        if time.monotonic() >= deadline:
            return reject("namespace_snapshot_timeout")
    except (OSError, ValueError, OverflowError):
        return reject("namespace_snapshot_io_error")
    return {**base, "status": "network_namespace_snapshot_observed",
            "network_namespace_snapshot_observed": True,
            "network_namespace_identity": target_key,
            "error": "runtime_attestation_required"}
