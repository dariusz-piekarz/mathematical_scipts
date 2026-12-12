"""L1.5.8b: local runtime profile validation, not runtime attestation.

No I/O, subprocess, HTTP, model discovery, installation or authority grants.
The configured identity and resource limits are declarations only.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import PurePosixPath

VERSION = "0.1.0"
MAX_PROFILE_BYTES = 4096
ENDPOINT = "http://127.0.0.1:11434/v1/responses"
_SHA = re.compile(r"[0-9a-f]{64}")
# Explicit tag avoids the runtime silently adding a default tag. The tag is
# still mutable; actual model identity must be verified separately.
_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}:[A-Za-z0-9][A-Za-z0-9_.-]{0,63}")
_VERSION = re.compile(r"(?:0|[1-9][0-9]{0,8})\.(?:0|[1-9][0-9]{0,8})\.(?:0|[1-9][0-9]{0,8})(?:-[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*)?(?:\+[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*)?")
_LICENSE = re.compile(r"[A-Za-z0-9][A-Za-z0-9.+-]{0,63}")
_LIMITS = {
    "ram_mib": (512, 65536),
    "cpu_threads": (1, 16),
    "timeout_seconds": (1, 600),
    "max_input_bytes": (1, 32768),
    "max_output_tokens": (1, 4096),
}
_FIELDS = {"schema_version", "runtime", "runtime_version", "endpoint",
           "model", "model_sha256", "license_id", "limits"}


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def _invalid_constant(_):
    raise ValueError("nonfinite number")


def _match(pattern, value):
    return type(value) is str and pattern.fullmatch(value) is not None


def validate_profile(raw: bytes | None) -> dict:
    """Validate a bounded JSON document, without probing any local service."""
    base = {"schema_version": 1, "validator_version": VERSION,
            "status": "blocked", "profile": None, "profile_sha256": None,
            "runtime_verified": False, "model_verified": False,
            "license_verified": False, "limits_enforced": False,
            "offline_verified": False, "transport_available": False,
            "available": False, "model_called": False,
            "automatic_fallback": False, "external_transfer_allowed": False,
            "external_cost_minor_units": 0, "execution_allowed": False,
            "certificate": False}

    def reject(error):
        return {**base, "error": error}

    if raw is None:
        return reject("profile_not_configured")
    if type(raw) is not bytes or not 1 <= len(raw) <= MAX_PROFILE_BYTES:
        return reject("invalid_profile_bytes")
    try:
        profile = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_pairs,
                             parse_constant=_invalid_constant)
    except (ValueError, RecursionError):
        return reject("invalid_profile_json")
    if type(profile) is not dict or set(profile) != _FIELDS:
        return reject("invalid_profile_fields")
    if type(profile["schema_version"]) is not int or profile["schema_version"] != 1:
        return reject("unsupported_profile_schema")
    if profile["runtime"] != "ollama" or type(profile["runtime"]) is not str:
        return reject("unsupported_runtime")
    if profile["endpoint"] != ENDPOINT or type(profile["endpoint"]) is not str:
        return reject("endpoint_not_allowed")
    if (not _match(_VERSION, profile["runtime_version"])
            or len(profile["runtime_version"]) > 48):
        return reject("invalid_runtime_version")
    if not _match(_NAME, profile["model"]):
        return reject("invalid_model_name")
    if not _match(_SHA, profile["model_sha256"]):
        return reject("invalid_model_digest")
    if not _match(_LICENSE, profile["license_id"]):
        return reject("invalid_license_id")
    limits = profile["limits"]
    if type(limits) is not dict or set(limits) != set(_LIMITS):
        return reject("invalid_limit_fields")
    for key, (lower, upper) in _LIMITS.items():
        value = limits[key]
        if type(value) is not int or not lower <= value <= upper:
            return reject("invalid_resource_limit")
    return {**base, "status": "profile_validated",
            "profile": profile, "profile_sha256": hashlib.sha256(raw).hexdigest(),
            "error": "runtime_attestation_required"}


def build_ollama_launch_plan(raw: bytes | None, *, executable: str,
                             models: str, private_home: str) -> dict:
    """Pure Linux launch declaration for an already trusted supervisor.

    The caller must establish real filesystem identity, private directories,
    binary/library integrity, resource controls and OS isolation separately.
    These environment hints target current Ollama, not arbitrary releases.
    Never launch a process here; no inherited environment or shell arguments.
    """
    checked = validate_profile(raw)
    base = {**checked, "status": "blocked", "profile": None,
            "launch_plan": None, "launch_plan_prepared": False}

    def reject(error):
        return {**base, "error": error}

    if checked["status"] != "profile_validated":
        return reject("profile_invalid")
    for value in (executable, models, private_home):
        if (type(value) is not str or not 1 <= len(value) <= 4096
                or not value.startswith("/") or value.startswith("//")
                or any(ord(char) < 32 or ord(char) == 127 for char in value)
                or ".." in PurePosixPath(value).parts
                or str(PurePosixPath(value)) != value or value == "/"):
            return reject("invalid_launch_path")
    exe, store, home = map(PurePosixPath, (executable, models, private_home))
    if (store.is_relative_to(home) or home.is_relative_to(store)
            or exe.is_relative_to(store) or exe.is_relative_to(home)
            or store.is_relative_to(exe) or home.is_relative_to(exe)):
        return reject("overlapping_launch_paths")
    limits = checked["profile"]["limits"]
    plan = {
        "argv": [executable, "serve"],
        "cwd": private_home,
        "env": {
            "HOME": private_home,
            "TMPDIR": private_home,
            "LANG": "C",
            "LC_ALL": "C",
            "OLLAMA_HOST": "127.0.0.1:11434",
            "OLLAMA_MODELS": models,
            "OLLAMA_NO_CLOUD": "1",
            "OLLAMA_NOPRUNE": "1",
            "OLLAMA_NUM_PARALLEL": "1",
            "OLLAMA_MAX_LOADED_MODELS": "1",
            "OLLAMA_KEEP_ALIVE": "0",
            "OLLAMA_DEBUG_LOG_REQUESTS": "0",
        },
        "resource_request": {"ram_mib": limits["ram_mib"],
                             "cpu_equivalents": limits["cpu_threads"],
                             "timeout_seconds": limits["timeout_seconds"]},
        "shell": False,
        "close_fds": True,
    }
    return {**base, "status": "launch_plan_prepared", "launch_plan": plan,
            "launch_plan_prepared": True, "error": "runtime_attestation_required"}
