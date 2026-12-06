"""Read the restricted legacy Ollama store relative to a trusted directory fd.

Linux-only first implementation. No symlink traversal, discovery, downloads,
inference, path input from GUI, or claim about the runtime's actual store.
"""
from __future__ import annotations

import math
import os
import re
import stat
import sys
import time
from contextlib import ExitStack
from pathlib import PurePosixPath

from backend import lean_local_artifact as artifact
from backend import lean_local_blobs as blobs
from backend import lean_local_manifest as manifest
from backend import lean_local_runtime as runtime
from backend import lean_local_runtime_binary as binary

VERSION = "0.1.0"
_COMPONENT = re.compile(r"[a-z0-9][a-z0-9_.-]*")
# Official quantization tags retain case (e.g. 7b-instruct-q4_K_M).
# Keep model names restricted; tags remain a single bounded path component.
_TAG_COMPONENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")


def supported():
    return (sys.platform == "linux"
            and all(hasattr(os, x) for x in ("O_DIRECTORY", "O_NOFOLLOW", "O_NONBLOCK", "O_CLOEXEC"))
            and os.open in os.supports_dir_fd and os.stat in os.supports_dir_fd
            and os.stat in os.supports_follow_symlinks)


def _directory(stack, parent, component):
    fd = os.open(component, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
                 | os.O_CLOEXEC, dir_fd=parent)
    stack.callback(os.close, fd)
    return fd


def _regular(stack, parent, component):
    before = os.stat(component, dir_fd=parent, follow_symlinks=False)
    if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
        raise ValueError("not a single-link regular file")
    fd = os.open(component, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
                 | os.O_CLOEXEC, dir_fd=parent)
    stack.callback(os.close, fd)
    after = os.fstat(fd)
    if (artifact._snapshot(before) != artifact._snapshot(after)
            or after.st_nlink != 1):
        raise ValueError("file changed while opening")
    return fd, after


def verify_store(raw_profile: bytes | None, *, expected_manifest_sha256: str,
                 root_fd: int, outer_deadline: float | None = None,
                 models_path: str | None = None, require_read_only: bool = False) -> dict:
    """Verify a snapshot of legacy library/model:tag under caller-owned root.

    The caller must open and trust the local models root, control it and its
    descendants against concurrent hostile writers, and retain root_fd. We
    close only descriptors opened here. No Windows fallback. No guarantee
    that Ollama uses this store, or that paths remain unchanged after return.
    Optional models_path binds the launch path to root_fd before and after
    verification, opening every directory without following symlinks. The
    trusted caller must prevent writers and mount/path changes until exec
    and throughout runtime use; the snapshots do not establish immutability.
    """
    base = {"schema_version": 1, "verifier_version": VERSION,
            "status": "blocked", "profile_sha256": None, "manifest_sha256": None,
            "store_snapshot_verified": False, "manifest_validated": False,
            "store_launch_path_observed": False,
            "store_read_only_observed": False,
            "blobs_integrity_verified": False, "artifact_integrity_verified": False,
            "verified_blob_count": 0, "verified_bytes": 0, "model_verified": False,
            "runtime_verified": False, "license_verified": False,
            "limits_enforced": False, "offline_verified": False,
            "transport_available": False, "available": False, "model_called": False,
            "automatic_fallback": False, "external_transfer_allowed": False,
            "external_cost_minor_units": 0, "execution_allowed": False,
            "certificate": False}

    def reject(error):
        return {**base, "error": error}

    checked = runtime.validate_profile(raw_profile)
    if checked["status"] != "profile_validated":
        return reject("profile_invalid")
    base["profile_sha256"] = checked["profile_sha256"]
    if not supported():
        return reject("store_platform_unsupported")
    if type(root_fd) is not int or root_fd < 0:
        return reject("invalid_root_descriptor")
    if type(require_read_only) is not bool:
        return reject("invalid_read_only_requirement")
    if models_path is not None and (
            type(models_path) is not str or not 1 <= len(models_path) <= 4096
            or not models_path.startswith("/") or models_path.startswith("//")
            or models_path == "/" or str(PurePosixPath(models_path)) != models_path
            or ".." in PurePosixPath(models_path).parts
            or any(ord(char) < 32 or ord(char) == 127 for char in models_path)):
        return reject("invalid_store_launch_path")
    if type(expected_manifest_sha256) is not str or not manifest._SHA.fullmatch(expected_manifest_sha256):
        return reject("manifest_digest_required")
    profile = checked["profile"]
    name, tag = profile["model"].split(":")
    if not _COMPONENT.fullmatch(name) or not _TAG_COMPONENT.fullmatch(tag):
        return reject("unsupported_store_model_name")
    deadline = time.monotonic() + profile["limits"]["timeout_seconds"]
    if outer_deadline is not None:
        try:
            if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except (ValueError, OverflowError):
            return reject("invalid_deadline")
        deadline = min(deadline, outer_deadline)
    if time.monotonic() >= deadline:
        return reject("store_timeout")

    try:
        if not stat.S_ISDIR(os.fstat(root_fd).st_mode):
            return reject("root_not_directory")
        def read_only(fd):
            return bool(os.fstatvfs(fd).f_flag & os.ST_RDONLY)
        if require_read_only and not read_only(root_fd):
            return reject("store_mount_writable")
        with ExitStack() as stack:
            parent = root_fd
            directory_links = []
            store_directories = [root_fd]
            if models_path is not None:
                path_fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
                stack.callback(os.close, path_fd)
                for part in PurePosixPath(models_path).parts[1:]:
                    if time.monotonic() >= deadline:
                        return reject("store_timeout")
                    child = _directory(stack, path_fd, part)
                    directory_links.append((path_fd, part, child))
                    path_fd = child
                held, named = os.fstat(root_fd), os.fstat(path_fd)
                if (held.st_dev, held.st_ino) != (named.st_dev, named.st_ino):
                    return reject("store_launch_root_mismatch")
                if require_read_only and not read_only(path_fd):
                    return reject("store_mount_writable")
                store_directories.append(path_fd)
            for part in ("manifests", "registry.ollama.ai", "library", name):
                if time.monotonic() >= deadline:
                    return reject("store_timeout")
                child = _directory(stack, parent, part)
                directory_links.append((parent, part, child))
                store_directories.append(child)
                parent = child
            fd, initial = _regular(stack, parent, tag)
            if not 1 <= initial.st_size <= manifest.MAX_MANIFEST_BYTES:
                return reject("manifest_size_out_of_bounds")
            raw = bytearray()
            while len(raw) < initial.st_size:
                if time.monotonic() >= deadline:
                    return reject("store_timeout")
                chunk = os.read(fd, initial.st_size - len(raw))
                if not chunk:
                    return reject("manifest_truncated")
                raw.extend(chunk)
            if os.read(fd, 1) or artifact._snapshot(os.fstat(fd)) != artifact._snapshot(initial):
                return reject("manifest_changed")
            raw = bytes(raw)
            result = manifest.validate_manifest(raw_profile, raw,
                                                expected_manifest_sha256=expected_manifest_sha256)
            if result["status"] != "manifest_validated":
                return reject("manifest_invalid")
            blob_dir = _directory(stack, root_fd, "blobs")
            directory_links.append((root_fd, "blobs", blob_dir))
            descriptors = {}
            blob_snapshots = {}
            for item in result["descriptors"]:
                if time.monotonic() >= deadline:
                    return reject("store_timeout")
                digest = item["sha256"]
                blob_fd, info = _regular(stack, blob_dir, "sha256-" + digest)
                descriptors[digest] = blob_fd
                blob_snapshots[digest] = artifact._snapshot(info)
            # A read-only root may contain writable submounts. Check every
            # held store directory and file, not just the root's mount.
            # Absolute-path ancestors need not be read-only; only the store
            # root and paths below it are part of the store policy.
            store_fds = [*store_directories, fd, *descriptors.values(), blob_dir]
            if require_read_only and not all(read_only(item) for item in store_fds):
                return reject("store_mount_writable")
            if time.monotonic() >= deadline:
                return reject("store_timeout")
            verified = blobs.verify_manifest_blobs(raw_profile, raw,
                                                   expected_manifest_sha256=expected_manifest_sha256,
                                                   descriptors=descriptors, outer_deadline=deadline)
            if verified.get("error") == "blob_timeout":
                return reject("store_timeout")
            if verified["status"] != "blobs_integrity_verified":
                return reject("blob_verification_failed")
            if (artifact._snapshot(os.fstat(fd)) != artifact._snapshot(initial)
                    or artifact._snapshot(os.stat(tag, dir_fd=parent, follow_symlinks=False))
                    != artifact._snapshot(initial)
                    or os.fstat(fd).st_nlink != 1):
                return reject("manifest_changed")
            # Recheck directory names and each blob name relative to the
            # original open parents; a renamed/replaced entry cannot pass
            # solely because its old file descriptor still hashes correctly.
            for parent_fd, part, child_fd in directory_links:
                if time.monotonic() >= deadline:
                    return reject("store_timeout")
                live = os.stat(part, dir_fd=parent_fd, follow_symlinks=False)
                held = os.fstat(child_fd)
                if (not stat.S_ISDIR(live.st_mode)
                        or (live.st_dev, live.st_ino) != (held.st_dev, held.st_ino)):
                    return reject("store_directory_changed")
            for digest, blob_fd in descriptors.items():
                if time.monotonic() >= deadline:
                    return reject("store_timeout")
                live = os.stat("sha256-" + digest, dir_fd=blob_dir, follow_symlinks=False)
                held = os.fstat(blob_fd)
                if (artifact._snapshot(live) != blob_snapshots[digest]
                        or artifact._snapshot(held) != blob_snapshots[digest]
                        or live.st_nlink != 1 or held.st_nlink != 1):
                    return reject("store_blob_changed")
            if time.monotonic() >= deadline:
                return reject("store_timeout")
            if require_read_only and not all(read_only(item) for item in store_fds):
                return reject("store_mount_writable")
        if time.monotonic() >= deadline:
            return reject("store_timeout")
        return {**base, "status": "store_snapshot_verified",
                "manifest_sha256": verified["manifest_sha256"],
                "store_snapshot_verified": True, "manifest_validated": True,
                "store_launch_path_observed": models_path is not None,
                "store_read_only_observed": require_read_only,
                "blobs_integrity_verified": True, "artifact_integrity_verified": True,
                "verified_blob_count": verified["verified_blob_count"],
                "verified_bytes": verified["verified_bytes"],
                "error": "runtime_attestation_required"}
    except (OSError, ValueError, OverflowError):
        return reject("store_io_error")


def preflight_local_artifacts(raw_profile: bytes | None, *, runtime_fd: int,
                              root_fd: int, expected_runtime_sha256: str,
                              expected_manifest_sha256: str) -> dict:
    """Combine independent local artifact snapshots under one deadline.

    Trusted caller owns both descriptors and controls writers. Binary reads
    advance the caller's offset. No path launch, download, model execution,
    signature or license attestation, or guarantee of later immutability.
    """
    checked = runtime.validate_profile(raw_profile)
    base = {**checked, "status": "blocked", "profile": None,
            "artifact_preflight_observed": False,
            "runtime_binary_sha256": None, "manifest_sha256": None,
            "verified_blob_count": 0, "verified_bytes": 0}

    def reject(error):
        return {**base, "error": error}

    if checked["status"] != "profile_validated":
        return reject("profile_invalid")
    if not supported():
        return reject("store_platform_unsupported")
    if any(type(fd) is not int or fd < 0 for fd in (runtime_fd, root_fd)):
        return reject("invalid_descriptor")
    if not runtime._match(runtime._SHA, expected_runtime_sha256):
        return reject("runtime_digest_required")
    if type(expected_manifest_sha256) is not str or not manifest._SHA.fullmatch(expected_manifest_sha256):
        return reject("manifest_digest_required")
    deadline = time.monotonic() + checked["profile"]["limits"]["timeout_seconds"]
    try:
        initial = artifact._snapshot(os.fstat(runtime_fd))
        initial_root = artifact._snapshot(os.fstat(root_fd))
        verified_binary = binary.verify_runtime_binary(
            raw_profile, runtime_fd, expected_runtime_sha256=expected_runtime_sha256,
            outer_deadline=deadline)
        if verified_binary["status"] != "runtime_binary_integrity_verified":
            return reject(verified_binary["error"])
        if time.monotonic() >= deadline:
            return reject("artifact_preflight_timeout")
        verified_store = verify_store(raw_profile, root_fd=root_fd,
                                      expected_manifest_sha256=expected_manifest_sha256,
                                      outer_deadline=deadline)
        if verified_store["status"] != "store_snapshot_verified":
            return reject(verified_store["error"])
        if (artifact._snapshot(os.fstat(runtime_fd)) != initial
                or artifact._snapshot(os.fstat(root_fd)) != initial_root):
            return reject("artifact_preflight_changed")
        if time.monotonic() >= deadline:
            return reject("artifact_preflight_timeout")
        return {**base, "status": "artifact_preflight_observed",
                "artifact_preflight_observed": True,
                "runtime_binary_sha256": verified_binary["runtime_binary_sha256"],
                "manifest_sha256": verified_store["manifest_sha256"],
                "verified_blob_count": verified_store["verified_blob_count"],
                "verified_bytes": verified_store["verified_bytes"],
                "error": "runtime_attestation_required"}
    except (OSError, ValueError, OverflowError):
        return reject("artifact_preflight_io_error")
