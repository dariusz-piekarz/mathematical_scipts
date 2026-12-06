"""Validate a restricted legacy Ollama manifest, without I/O or inference.

A valid manifest only binds declarations to pinned bytes. It neither verifies
blob contents nor establishes that a named model is installed or loaded.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import re

from backend import lean_local_runtime as runtime
from backend import lean_local_artifact as artifact

VERSION = "0.1.0"
MAX_MANIFEST_BYTES = 64 * 1024
MAX_LAYERS = 32
MAX_JSON_DEPTH = 8
MAX_METADATA_BYTES = 16 * 1024**2
MANIFEST_TYPE = "application/vnd.docker.distribution.manifest.v2+json"
CONFIG_TYPE = "application/vnd.docker.container.image.v1+json"
MODEL_TYPE = "application/vnd.ollama.image.model"
METADATA_TYPES = frozenset("application/vnd.ollama.image." + name for name in
                           ("template", "system", "license", "params", "messages"))
_DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
_SHA = re.compile(r"[0-9a-f]{64}")


def _bounded_nesting(raw):
    """Bound JSON container nesting independently of Python decoder limits.

    Strings and their escapes do not contribute to nesting. Syntax validation
    remains the responsibility of the JSON decoder.
    """
    depth = 0
    quoted = escaped = False
    for byte in raw:
        if quoted:
            if escaped:
                escaped = False
            elif byte == 92:
                escaped = True
            elif byte == 34:
                quoted = False
        elif byte == 34:
            quoted = True
        elif byte in (91, 123):
            depth += 1
            if depth > MAX_JSON_DEPTH:
                return False
        elif byte in (93, 125):
            depth -= 1
            if depth < 0:
                return False
    return depth == 0 and not quoted


def _descriptor(value, allowed):
    if type(value) is not dict or set(value) != {"mediaType", "digest", "size"}:
        return None
    kind, digest, size = value["mediaType"], value["digest"], value["size"]
    if type(kind) is not str or kind not in allowed:
        return None
    if type(digest) is not str or not _DIGEST.fullmatch(digest):
        return None
    limit = artifact.MAX_ARTIFACT_BYTES if kind == MODEL_TYPE else MAX_METADATA_BYTES
    if type(size) is not int or not 1 <= size <= limit:
        return None
    return {"media_type": kind, "sha256": digest[7:], "size_bytes": size}


def validate_manifest(raw_profile: bytes | None, raw_manifest: bytes | None, *,
                      expected_manifest_sha256: str) -> dict:
    """Check exact manifest bytes and a single declared model layer.

    Expected manifest digest is supplied by trusted configuration, not learned
    from the untrusted manifest. No filesystem paths or network are accepted.
    """
    base = {"schema_version": 1, "validator_version": VERSION,
            "status": "blocked", "profile_sha256": None, "manifest_sha256": None,
            "model": None, "descriptors": None, "manifest_validated": False,
            "artifact_integrity_verified": False, "model_verified": False,
            "runtime_verified": False, "license_verified": False,
            "limits_enforced": False, "offline_verified": False,
            "transport_available": False, "available": False, "model_called": False,
            "automatic_fallback": False, "external_transfer_allowed": False,
            "external_cost_minor_units": 0, "execution_allowed": False,
            "certificate": False}

    def reject(error):
        return {**base, "error": error}

    result = runtime.validate_profile(raw_profile)
    if result["status"] != "profile_validated":
        return reject("profile_invalid")
    base["profile_sha256"] = result["profile_sha256"]
    if type(raw_manifest) is not bytes or not 1 <= len(raw_manifest) <= MAX_MANIFEST_BYTES:
        return reject("invalid_manifest_bytes")
    if type(expected_manifest_sha256) is not str or not _SHA.fullmatch(expected_manifest_sha256):
        return reject("manifest_digest_required")
    digest = hashlib.sha256(raw_manifest).hexdigest()
    if not hmac.compare_digest(digest, expected_manifest_sha256):
        return reject("manifest_digest_mismatch")
    if not _bounded_nesting(raw_manifest):
        return reject("invalid_manifest_json")
    try:
        manifest = json.loads(raw_manifest.decode("utf-8"),
                              object_pairs_hook=runtime._unique_pairs,
                              parse_constant=runtime._invalid_constant)
    except (ValueError, RecursionError):
        return reject("invalid_manifest_json")
    if type(manifest) is not dict or set(manifest) != {"schemaVersion", "mediaType", "config", "layers"}:
        return reject("invalid_manifest_fields")
    if (type(manifest["schemaVersion"]) is not int or manifest["schemaVersion"] != 2
            or manifest["mediaType"] != MANIFEST_TYPE):
        return reject("unsupported_manifest_format")
    config = _descriptor(manifest["config"], {CONFIG_TYPE})
    if config is None:
        return reject("invalid_config_descriptor")
    layers = manifest["layers"]
    if type(layers) is not list or not 1 <= len(layers) <= MAX_LAYERS:
        return reject("invalid_layer_count")
    descriptors = [config]
    for layer in layers:
        item = _descriptor(layer, METADATA_TYPES | {MODEL_TYPE})
        if item is None:
            return reject("unsupported_layer_descriptor")
        descriptors.append(item)
    weights = [x for x in descriptors if x["media_type"] == MODEL_TYPE]
    if len(weights) != 1:
        return reject("single_model_layer_required")
    if len({x["sha256"] for x in descriptors}) != len(descriptors):
        return reject("duplicate_blob_digest")
    # The pilot has no precedence rules for conflicting metadata. Multiple
    # distinct license texts are allowed, but other metadata is singleton.
    singleton_kinds = METADATA_TYPES - {"application/vnd.ollama.image.license"}
    seen = set()
    for item in descriptors:
        kind = item["media_type"]
        if kind in singleton_kinds:
            if kind in seen:
                return reject("duplicate_metadata_type")
            seen.add(kind)
    if sum(x["size_bytes"] for x in descriptors) > artifact.MAX_ARTIFACT_BYTES:
        return reject("manifest_total_size_exceeded")
    profile = result["profile"]
    if not hmac.compare_digest(weights[0]["sha256"], profile["model_sha256"]):
        return reject("model_digest_mismatch")
    return {**base, "status": "manifest_validated",
            "manifest_sha256": digest, "model": profile["model"],
            "descriptors": descriptors, "manifest_validated": True,
            "error": "blob_and_runtime_attestation_required"}
