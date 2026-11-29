"""Bounded integrity check of a separately pinned local runtime binary.

This checks bytes of a trusted caller-owned binary descriptor, not the
identity/version of a running process, authenticity, licensing or isolation.
It does not open a path, invoke a program, use HTTP or authorize inference.
"""
from __future__ import annotations

import hashlib
import hmac
import math
import os
import stat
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
