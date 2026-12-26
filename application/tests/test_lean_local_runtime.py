"""L1.5.8b profile tests; no local service or model is required."""
import hashlib
import json
import os
import unittest
from unittest.mock import patch
from backend import lean_local_runtime as runtime


def fixture():
    return {"schema_version": 1, "runtime": "ollama",
            "runtime_version": "0.0.0", "endpoint": runtime.ENDPOINT,
            "model": "fixture:q4", "model_sha256": "a" * 64,
            "license_id": "Apache-2.0",
            "limits": {"ram_mib": 8192, "cpu_threads": 4,
                       "timeout_seconds": 120, "max_input_bytes": 4096,
                       "max_output_tokens": 1024}}


def encode(value):
    return json.dumps(value).encode("utf-8")


class LocalRuntimeProfileTests(unittest.TestCase):
    def assert_no_authority(self, result):
        for key in ("runtime_verified", "model_verified", "license_verified",
                    "limits_enforced", "offline_verified", "transport_available",
                    "available", "model_called", "automatic_fallback",
                    "external_transfer_allowed", "execution_allowed", "certificate"):
            self.assertIs(result[key], False, key)
        self.assertEqual(result["external_cost_minor_units"], 0)

    def test_valid_declaration_does_not_enable_runtime(self):
        raw = encode(fixture())
        r = runtime.validate_profile(raw)
        self.assertEqual(r["status"], "profile_validated")
        self.assertEqual(r["profile"], fixture())
        self.assertEqual(r["profile_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(r["error"], "runtime_attestation_required")
        self.assert_no_authority(r)
        self.assertNotEqual(runtime.validate_profile(raw + b" ")["profile_sha256"],
                            r["profile_sha256"])

    def test_malformed_bytes_and_json(self):
        for raw in (None, "", b"", b"\xff", b"{" * 4097, b"[" * 1500,
                    b'{"a":1,"a":2}', b'{"a":NaN}', b"null", b"[]"):
            with self.subTest(raw_type=type(raw), size=len(raw) if raw is not None else 0):
                r = runtime.validate_profile(raw)
                self.assertEqual(r["status"], "blocked")
                self.assertIsNone(r["profile"])
                self.assert_no_authority(r)

    def test_only_exact_loopback_endpoint(self):
        for endpoint in ("https://127.0.0.1:11434/v1/responses",
                         "http://localhost:11434/v1/responses",
                         "http://127.0.0.1:11434/v1/responses?cloud=1",
                         "http://127.0.0.1@remote.invalid/v1/responses",
                         "http://[::1]:11434/v1/responses", runtime.ENDPOINT + "/"):
            r = runtime.validate_profile(encode({**fixture(), "endpoint": endpoint}))
            self.assertEqual(r["error"], "endpoint_not_allowed")
            self.assert_no_authority(r)

    def test_schema_identity_and_unknown_fields(self):
        for change in ({"schema_version": True}, {"schema_version": 1.0},
                       {"runtime": "other"}, {"runtime_version": ""},
                       {"model": "bad/model"}, {"model": "a\nb"},
                       {"model_sha256": "A" * 64}, {"license_id": ""},
                       {"offline_verified": True}, {"api_key": "fixture"}):
            r = runtime.validate_profile(encode({**fixture(), **change}))
            self.assertEqual(r["status"], "blocked")
            self.assert_no_authority(r)

    def test_exact_limit_fields_and_types(self):
        for key, (lo, hi) in runtime._LIMITS.items():
            for value in (True, float(lo), str(lo), lo - 1, hi + 1):
                f = fixture()
                f["limits"][key] = value
                r = runtime.validate_profile(encode(f))
                self.assertEqual(r["error"], "invalid_resource_limit", (key, value))
                self.assert_no_authority(r)
        f = fixture()
        f["limits"]["extra"] = 1
        self.assertEqual(runtime.validate_profile(encode(f))["error"], "invalid_limit_fields")

    def test_duplicate_nested_fields_and_missing_fields(self):
        raw = encode(fixture()).replace(b'"ram_mib": 8192',
                                        b'"ram_mib": 8192, "ram_mib": 4096')
        self.assertEqual(runtime.validate_profile(raw)["error"], "invalid_profile_json")
        for key in fixture():
            f = fixture()
            del f[key]
            self.assertEqual(runtime.validate_profile(encode(f))["error"], "invalid_profile_fields")

    def test_explicit_model_tag_and_release_version(self):
        for model in ("fixture", "fixture:", "fixture:bad/tag", "fixture:tag:extra"):
            r = runtime.validate_profile(encode({**fixture(), "model": model}))
            self.assertEqual(r["error"], "invalid_model_name")
            self.assert_no_authority(r)
        for version in ("1", "1foo", "0.01.2", "0.1.2-",
                        "0.1.2+" + "a" * 50):
            r = runtime.validate_profile(encode({**fixture(), "runtime_version": version}))
            self.assertEqual(r["error"], "invalid_runtime_version")
            self.assert_no_authority(r)
        for version in ("0.1.2", "0.1.2-rc.1", "0.1.2+local"):
            r = runtime.validate_profile(encode({**fixture(), "runtime_version": version}))
            self.assertEqual(r["status"], "profile_validated")
            self.assert_no_authority(r)

    def test_inclusive_limit_and_profile_byte_boundaries(self):
        for boundary in (0, 1):
            f = fixture()
            f["limits"] = {key: pair[boundary] for key, pair in runtime._LIMITS.items()}
            r = runtime.validate_profile(encode(f))
            self.assertEqual(r["status"], "profile_validated")
            self.assert_no_authority(r)
        raw = encode(fixture())
        exact = raw + b" " * (runtime.MAX_PROFILE_BYTES - len(raw))
        r = runtime.validate_profile(exact)
        self.assertEqual(r["status"], "profile_validated")
        self.assert_no_authority(r)
        self.assertEqual(runtime.validate_profile(exact + b" ")["error"],
                         "invalid_profile_bytes")


    def test_fixed_linux_launch_plan_does_not_inherit_environment(self):
        with patch.dict(os.environ, {"HTTP_PROXY": "http://example.invalid",
                                     "OLLAMA_HOST": "0.0.0.0",
                                     "LD_PRELOAD": "/untrusted.so",
                                     "OLLAMA_MODELS": "/wrong",
                                     "HOME": "/user"}, clear=True):
            result = runtime.build_ollama_launch_plan(
                encode(fixture()), executable="/opt/atlas/ollama",
                models="/srv/atlas/models", private_home="/run/atlas/private")
        self.assertEqual(result["status"], "launch_plan_prepared")
        self.assert_no_authority(result)
        plan = result["launch_plan"]
        self.assertEqual(plan["argv"], ["/opt/atlas/ollama", "serve"])
        self.assertEqual(plan["cwd"], "/run/atlas/private")
        self.assertFalse(plan["shell"])
        self.assertTrue(plan["close_fds"])
        self.assertEqual(plan["env"]["OLLAMA_HOST"], "127.0.0.1:11434")
        self.assertEqual(plan["env"]["OLLAMA_MODELS"], "/srv/atlas/models")
        self.assertEqual(plan["env"]["OLLAMA_NO_CLOUD"], "1")
        self.assertEqual(plan["env"]["HOME"], "/run/atlas/private")
        self.assertFalse({"HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "LD_PRELOAD",
                          "LD_LIBRARY_PATH", "PATH"} & plan["env"].keys())
        self.assertEqual(plan["resource_request"], {"ram_mib": 8192,
                         "cpu_equivalents": 4, "timeout_seconds": 120})

    def test_launch_plan_rejects_bad_paths_and_overlaps(self):
        defaults = {"executable": "/opt/atlas/ollama", "models": "/srv/models",
                    "private_home": "/run/atlas/private"}
        for path in ("relative", "/", "//server/ollama", "/x/../y", "/x//y",
                     "/x/./y", "/x\x00y", "/x\ny", "/x/", True):
            with self.subTest(path=path):
                result = runtime.build_ollama_launch_plan(
                    encode(fixture()), **{**defaults, "executable": path})
                self.assertEqual(result["error"], "invalid_launch_path")
                self.assertIsNone(result["launch_plan"])
                self.assert_no_authority(result)
        for override in ({"models": "/run/atlas/private/models"},
                         {"executable": "/srv/models/ollama"},
                         {"private_home": "/opt/atlas"}):
            result = runtime.build_ollama_launch_plan(
                encode(fixture()), **{**defaults, **override})
            self.assertEqual(result["error"], "overlapping_launch_paths")
            self.assert_no_authority(result)
        self.assertEqual(runtime.build_ollama_launch_plan(b"{}", **defaults)["error"],
                         "profile_invalid")
