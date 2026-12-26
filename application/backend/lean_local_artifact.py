"""Local weight artifact integrity check; never authorizes inference.

Only a caller-owned, already-open regular binary file descriptor is accepted.
The trusted local caller must select/open the intended file and hold exclusive
control of the descriptor during the check. No path, URL, subprocess or HTTP
input is accepted. A matching digest is not a model/runtime attestation.
"""
from __future__ import annotations

import hashlib
import hmac
import os
import stat
import time

from backend import lean_local_runtime as runtime

VERSION = "0.1.0"
MAX_ARTIFACT_BYTES = 64 * 1024**3
CHUNK_BYTES = 1024**2


def _snapshot(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns)


def verify_weight_artifact(raw_profile: bytes | None, fd: int, *,
                           max_bytes: int = MAX_ARTIFACT_BYTES) -> dict:
    """Hash the full artifact with bounded memory and a cooperative deadline.

    Does not open, close or rewind fd; requires offset zero and consumes the
    bytes read. Use only a trusted, local, binary, read-only descriptor.
    The cooperative deadline cannot interrupt a blocked operating-system read.
    No claim is made about immutable storage or which weights a runtime loads.
    """
    base = {"schema_version": 1, "verifier_version": VERSION,
            "status": "blocked", "profile_sha256": None,
            "artifact_sha256": None, "artifact_bytes": None,
            "artifact_integrity_verified": False, "model_verified": False,
            "runtime_verified": False, "license_verified": False,
            "limits_enforced": False, "offline_verified": False,
            "transport_available": False, "available": False,
            "model_called": False, "automatic_fallback": False,
            "external_transfer_allowed": False, "external_cost_minor_units": 0,
            "execution_allowed": False, "certificate": False}

    def reject(error):
        return {**base, "error": error}

    profile_result = runtime.validate_profile(raw_profile)
    if profile_result["status"] != "profile_validated":
        return reject("profile_invalid")
    base["profile_sha256"] = profile_result["profile_sha256"]
    profile = profile_result["profile"]
    if type(fd) is not int or fd < 0:
        return reject("invalid_descriptor")
    if type(max_bytes) is not int or not 1 <= max_bytes <= MAX_ARTIFACT_BYTES:
        return reject("invalid_artifact_limit")
    deadline = time.monotonic() + profile["limits"]["timeout_seconds"]
    try:
        initial = os.fstat(fd)
        if not stat.S_ISREG(initial.st_mode):
            return reject("not_regular_file")
        if not 1 <= initial.st_size <= max_bytes:
            return reject("artifact_size_out_of_bounds")
        if os.lseek(fd, 0, os.SEEK_CUR) != 0:
            return reject("descriptor_not_at_start")
        digest = hashlib.sha256()
        remaining = initial.st_size
        while remaining:
            if time.monotonic() >= deadline:
                return reject("artifact_timeout")
            chunk = os.read(fd, min(CHUNK_BYTES, remaining))
            if not chunk:
                return reject("artifact_truncated")
            digest.update(chunk)
            remaining -= len(chunk)
        if time.monotonic() >= deadline:
            return reject("artifact_timeout")
        # A one-byte EOF probe detects growth even if metadata is stale.
        if os.read(fd, 1):
            return reject("artifact_changed")
        final = os.fstat(fd)
        final_offset = os.lseek(fd, 0, os.SEEK_CUR)
        if time.monotonic() >= deadline:
            return reject("artifact_timeout")
        if (_snapshot(initial) != _snapshot(final)
                or final_offset != initial.st_size):
            return reject("artifact_changed")
    except (OSError, OverflowError, ValueError):
        return reject("artifact_io_error")

    actual = digest.hexdigest()
    if not hmac.compare_digest(actual, profile["model_sha256"]):
        return reject("artifact_digest_mismatch")
    return {**base, "status": "artifact_integrity_verified",
            "artifact_sha256": actual, "artifact_bytes": initial.st_size,
            "artifact_integrity_verified": True,
            "error": "runtime_attestation_required"}
