"""Strict Ollama GET /api/version reply contract; no HTTP or attestation.

A matching reported version is not proof of the responder's identity,
the installed executable, isolation, provenance or license. A future trusted
transport must bind the response to a supervised isolated runtime.
"""
from __future__ import annotations

import hashlib
import json

from backend import lean_local_runtime as runtime

VERSION = "0.1.0"
VERSION_PATH = "/api/version"
MAX_REPLY_BYTES = 1024
MAX_JSON_DEPTH = 8


def _bounded_nesting(raw: bytes) -> bool:
    """Reject excessive JSON nesting before using the platform decoder."""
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


def validate_version_reply(raw_profile: bytes | None, body: bytes, *,
                           http_status: int, content_type: str) -> dict:
    """Validate already captured metadata and exact bytes, without I/O.

    The caller supplies untrusted response metadata, not proof of delivery.
    Only a single successful JSON response with exactly one version field
    is supported. Never follows redirects or makes network calls.
    """
    base = {"schema_version": 1, "validator_version": VERSION,
            "status": "blocked", "profile_sha256": None,
            "version_reply_sha256": None, "reported_version": None,
            "version_reply_matches_profile": False,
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
    if type(http_status) is not int or http_status != 200:
        return reject("version_http_status_invalid")
    if (type(content_type) is not str or len(content_type) > 64
            or not content_type.isascii()):
        return reject("version_content_type_invalid")
    # Conservative pilot: accept the media type used by the API and its
    # conventional UTF-8 parameter. Do not silently accept other encodings.
    if content_type.lower() not in ("application/json", "application/json; charset=utf-8"):
        return reject("version_content_type_invalid")
    if type(body) is not bytes or not 1 <= len(body) <= MAX_REPLY_BYTES:
        return reject("version_reply_bytes_invalid")
    if not _bounded_nesting(body):
        return reject("version_reply_json_invalid")
    try:
        reply = json.loads(body.decode("utf-8"),
                           object_pairs_hook=runtime._unique_pairs,
                           parse_constant=runtime._invalid_constant)
    except (ValueError, RecursionError):
        return reject("version_reply_json_invalid")
    if type(reply) is not dict or set(reply) != {"version"}:
        return reject("version_reply_fields_invalid")
    reported = reply["version"]
    if (type(reported) is not str or len(reported) > 48
            or not runtime._match(runtime._VERSION, reported)):
        return reject("reported_version_invalid")
    if reported != checked["profile"]["runtime_version"]:
        return reject("reported_version_mismatch")
    return {**base, "status": "version_reply_matches_profile",
            "version_reply_matches_profile": True,
            "version_reply_sha256": hashlib.sha256(body).hexdigest(),
            "reported_version": reported,
            "error": "runtime_attestation_required"}
