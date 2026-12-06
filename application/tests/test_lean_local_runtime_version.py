"""Synthetic Ollama version replies; no real service or network."""
import hashlib
import json
import unittest

from backend import lean_local_runtime_version as version
from tests.test_lean_local_artifact import profile


class RuntimeVersionTests(unittest.TestCase):
    def setUp(self):
        self.raw = profile(b"weights")

    def verify(self, body=b'{"version":"0.1.2"}', **kwargs):
        options = {"http_status": 200, "content_type": "application/json", **kwargs}
        raw = options.pop("raw_profile", self.raw)
        result = version.validate_version_reply(raw, body, **options)
        for flag in ("runtime_verified", "runtime_version_verified",
                     "model_verified", "license_verified", "limits_enforced",
                     "offline_verified", "transport_available", "available",
                     "model_called", "automatic_fallback", "external_transfer_allowed",
                     "execution_allowed", "certificate"):
            self.assertIs(result[flag], False, flag)
        self.assertEqual(result["external_cost_minor_units"], 0)
        if result["status"] == "blocked":
            self.assertIs(result["version_reply_matches_profile"], False)
            self.assertIsNone(result["reported_version"])
            self.assertIsNone(result["version_reply_sha256"])
        return result

    def test_exact_reply_binds_bytes_and_profile_not_runtime(self):
        body = b'{ "version": "0.1.2" }\n'
        result = self.verify(body, content_type="application/json; charset=UTF-8")
        self.assertEqual(result["status"], "version_reply_matches_profile")
        self.assertIs(result["version_reply_matches_profile"], True)
        self.assertEqual(result["reported_version"], "0.1.2")
        self.assertEqual(result["version_reply_sha256"], hashlib.sha256(body).hexdigest())
        self.assertEqual(result["profile_sha256"], hashlib.sha256(self.raw).hexdigest())
        self.assertEqual(result["error"], "runtime_attestation_required")

    def test_mismatch_and_exact_prerelease(self):
        self.assertEqual(self.verify(b'{"version":"0.1.3"}')["error"],
                         "reported_version_mismatch")
        data = json.loads(self.raw)
        data["runtime_version"] = "0.1.2-rc.1+build"
        raw = json.dumps(data).encode()
        self.assertEqual(self.verify(b'{"version":"0.1.2-rc.1+build"}', raw_profile=raw)["status"],
                         "version_reply_matches_profile")
        self.assertEqual(self.verify(raw_profile=raw)["error"], "reported_version_mismatch")

    def test_invalid_http_metadata(self):
        for status in (True, 200.0, "200", 201, 301, 302, 307, 401, 500):
            with self.subTest(status=status):
                self.assertEqual(self.verify(http_status=status)["error"],
                                 "version_http_status_invalid")
        for mime in (None, b"application/json", "text/html",
                     "application/json; charset=latin1", "application/json\n"):
            with self.subTest(mime=mime):
                self.assertEqual(self.verify(content_type=mime)["error"],
                                 "version_content_type_invalid")

    def test_size_bound_and_bytes_type(self):
        valid = b'{"version":"0.1.2"}'
        exact = valid + b" " * (version.MAX_REPLY_BYTES - len(valid))
        self.assertEqual(self.verify(exact)["status"], "version_reply_matches_profile")
        for body in (b"", exact + b" ", bytearray(valid), valid.decode()):
            with self.subTest(body_type=type(body)):
                self.assertEqual(self.verify(body)["error"], "version_reply_bytes_invalid")

    def test_json_duplicate_trailing_and_encoding(self):
        for body in (b'{"version":"0.1.2","version":"0.1.2"}',
                     b'{"version":"0.1.2"}{}', b'{"version":NaN}',
                     b'{"version":Infinity}', b'\xff', b'\xef\xbb\xbf{}'):
            with self.subTest(body=body):
                self.assertEqual(self.verify(body)["error"], "version_reply_json_invalid")

    def test_unexpected_fields_and_types(self):
        for body in (b'{}', b'[]', b'null', b'{"version":"0.1.2","available":true}'):
            with self.subTest(body=body):
                self.assertEqual(self.verify(body)["error"], "version_reply_fields_invalid")
        for value in (True, None, 123, [], {}, "v0.1.2", "0.01.2",
                      "0.1.2\n", "0.1.2+" + "a" * 50):
            with self.subTest(value=value):
                body = json.dumps({"version": value}).encode()
                self.assertEqual(self.verify(body)["error"], "reported_version_invalid")

    def test_nesting_boundary_is_independent_of_decoder(self):
        def nested(count):
            return b'{"version":' + b"[" * count + b"0" + b"]" * count + b"}"
        self.assertEqual(self.verify(nested(version.MAX_JSON_DEPTH - 1))["error"],
                         "reported_version_invalid")
        for count in (version.MAX_JSON_DEPTH, 400):
            with self.subTest(count=count):
                self.assertEqual(self.verify(nested(count))["error"],
                                 "version_reply_json_invalid")

    def test_escaped_strings_and_duplicate_keys(self):
        self.assertEqual(self.verify(b'{"ver\\u0073ion":"0.1.\\u0032"}')["status"],
                         "version_reply_matches_profile")
        self.assertEqual(self.verify(b'{"version":"0.1.2","ver\\u0073ion":"0.1.2"}')["error"],
                         "version_reply_json_invalid")
        body = json.dumps({"version": 'x"\\' + "[" * 100}).encode()
        self.assertEqual(self.verify(body)["error"], "reported_version_invalid")
        self.assertEqual(self.verify(content_type="application/json; charset=utf-\uff18")["error"],
                         "version_content_type_invalid")

    def test_invalid_profile_blocks(self):
        self.assertEqual(self.verify(raw_profile=b"{}")["error"], "profile_invalid")
