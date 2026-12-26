"""Verify every blob of a pinned restricted Ollama manifest.

Only trusted caller-owned binary regular file descriptors are accepted. No
filesystem path resolution, runtime probing, network or inference authority.
"""
from __future__ import annotations

import hashlib
import hmac
import math
import os
import stat
import time

from backend import lean_local_artifact as artifact
from backend import lean_local_manifest as manifest
from backend import lean_local_runtime as runtime

VERSION = "0.1.0"


def verify_manifest_blobs(raw_profile: bytes | None, raw_manifest: bytes | None,
                          *, expected_manifest_sha256: str,
                          descriptors: dict[str, int],
                          outer_deadline: float | None = None) -> dict:
    """Consume all supplied descriptors, under one cooperative deadline.

    Caller must hold exclusive control of read-only binary descriptors at
    offset zero, opened from trusted local storage. Neither closes nor
    rewinds descriptors. Does not guarantee immutable storage after return.
    """
    base = {"schema_version": 1, "verifier_version": VERSION,
            "status": "blocked", "profile_sha256": None, "manifest_sha256": None,
            "manifest_validated": False, "blobs_integrity_verified": False,
            "artifact_integrity_verified": False, "verified_blob_count": 0,
            "verified_bytes": 0, "model_verified": False,
            "runtime_verified": False, "license_verified": False,
            "limits_enforced": False, "offline_verified": False,
            "transport_available": False, "available": False,
            "model_called": False, "automatic_fallback": False,
            "external_transfer_allowed": False, "external_cost_minor_units": 0,
            "execution_allowed": False, "certificate": False}

    def reject(error):
        return {**base, "error": error}

    checked = manifest.validate_manifest(raw_profile, raw_manifest,
                                         expected_manifest_sha256=expected_manifest_sha256)
    if checked["status"] != "manifest_validated":
        return reject("manifest_invalid")
    base.update(profile_sha256=checked["profile_sha256"],
                manifest_sha256=checked["manifest_sha256"], manifest_validated=True)
    items = checked["descriptors"]
    if type(descriptors) is not dict or len(descriptors) != len(items):
        return reject("descriptor_inventory_mismatch")
    # Validate and consume the same bounded snapshot of the caller's mapping.
    fds = dict(descriptors)
    if (len(fds) != len(items)
            or any(type(key) is not str for key in fds)
            or set(fds) != {item["sha256"] for item in items}):
        return reject("descriptor_inventory_mismatch")
    if any(type(fd) is not int or fd < 0 for fd in fds.values()):
        return reject("invalid_descriptor")
    if len(set(fds.values())) != len(fds):
        return reject("duplicate_descriptor")
    profile = runtime.validate_profile(raw_profile)["profile"]
    deadline = time.monotonic() + profile["limits"]["timeout_seconds"]
    if outer_deadline is not None:
        if type(outer_deadline) not in (int, float):
            return reject("invalid_deadline")
        try:
            if not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except OverflowError:
            return reject("invalid_deadline")
        deadline = min(deadline, outer_deadline)
    snapshots = {}
    identities = set()

    try:
        # Preflight the entire inventory before reading any blob.
        for item in items:
            if time.monotonic() >= deadline:
                return reject("blob_timeout")
            fd = fds[item["sha256"]]
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode):
                return reject("not_regular_file")
            if info.st_size != item["size_bytes"]:
                return reject("blob_size_mismatch")
            identity = (info.st_dev, info.st_ino)
            if identity in identities:
                return reject("duplicate_file_identity")
            identities.add(identity)
            if os.lseek(fd, 0, os.SEEK_CUR) != 0:
                return reject("descriptor_not_at_start")
            snapshots[fd] = artifact._snapshot(info)

        for item in items:
            fd = fds[item["sha256"]]
            remaining = item["size_bytes"]
            digest = hashlib.sha256()
            while remaining:
                if time.monotonic() >= deadline:
                    return reject("blob_timeout")
                chunk = os.read(fd, min(artifact.CHUNK_BYTES, remaining))
                if not chunk:
                    return reject("blob_truncated")
                digest.update(chunk)
                remaining -= len(chunk)
            if time.monotonic() >= deadline:
                return reject("blob_timeout")
            if os.read(fd, 1):
                return reject("blob_changed")
            if not hmac.compare_digest(digest.hexdigest(), item["sha256"]):
                return reject("blob_digest_mismatch")

        # Recheck earlier files after all reads, not only after each blob.
        for item in items:
            fd = fds[item["sha256"]]
            if time.monotonic() >= deadline:
                return reject("blob_timeout")
            if (artifact._snapshot(os.fstat(fd)) != snapshots[fd]
                    or os.lseek(fd, 0, os.SEEK_CUR) != item["size_bytes"]):
                return reject("blob_changed")
        if time.monotonic() >= deadline:
            return reject("blob_timeout")
    except (OSError, OverflowError, ValueError):
        return reject("blob_io_error")

    return {**base, "status": "blobs_integrity_verified",
            "blobs_integrity_verified": True, "artifact_integrity_verified": True,
            "verified_blob_count": len(items),
            "verified_bytes": sum(item["size_bytes"] for item in items),
            "error": "runtime_attestation_required"}
