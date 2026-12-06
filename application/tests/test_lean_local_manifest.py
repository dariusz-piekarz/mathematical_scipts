"""Restricted Ollama manifest tests with synthetic descriptors only."""
import hashlib
import json
import unittest

from backend import lean_local_manifest as manifest
from backend import lean_local_artifact as artifact
from tests.test_lean_local_artifact import profile


def descriptor(kind, data):
    return {"mediaType": kind, "digest": "sha256:" + hashlib.sha256(data).hexdigest(),
            "size": len(data)}


def fixture():
    return {"schemaVersion": 2, "mediaType": manifest.MANIFEST_TYPE,
            "config": descriptor(manifest.CONFIG_TYPE, b"config"),
            "layers": [descriptor(manifest.MODEL_TYPE, b"weights"),
                       descriptor("application/vnd.ollama.image.license", b"license")]}


def run(value):
    raw = json.dumps(value).encode("utf-8")
    return manifest.validate_manifest(profile(b"weights"), raw,
                                      expected_manifest_sha256=hashlib.sha256(raw).hexdigest())


class LocalManifestTests(unittest.TestCase):
    def assert_no_authority(self, result):
        for key in ("artifact_integrity_verified", "model_verified", "runtime_verified",
                    "license_verified", "limits_enforced", "offline_verified",
                    "transport_available", "available", "model_called",
                    "automatic_fallback", "external_transfer_allowed", "execution_allowed",
                    "certificate"):
            self.assertIs(result[key], False, key)
        self.assertEqual(result["external_cost_minor_units"], 0)

    def test_valid_manifest_binds_ordered_descriptors_without_authority(self):
        value = fixture()
        r = run(value)
        self.assertEqual(r["status"], "manifest_validated")
        self.assertEqual(r["model"], "fixture:q4")
        self.assertEqual(r["manifest_sha256"], hashlib.sha256(json.dumps(value).encode()).hexdigest())
        self.assertEqual(r["descriptors"][1]["sha256"], hashlib.sha256(b"weights").hexdigest())
        self.assertEqual(r["descriptors"][1]["size_bytes"], 7)
        self.assert_no_authority(r)

    def test_exact_manifest_pin_and_profile(self):
        raw = json.dumps(fixture()).encode()
        digest = hashlib.sha256(raw).hexdigest()
        for p, data, pin, error in (
                (None, raw, digest, "profile_invalid"),
                (profile(b"weights"), raw + b" ", digest, "manifest_digest_mismatch"),
                (profile(b"weights"), raw, "", "manifest_digest_required"),
                (profile(b"other"), raw, digest, "model_digest_mismatch")):
            r = manifest.validate_manifest(p, data, expected_manifest_sha256=pin)
            self.assertEqual(r["error"], error)
            self.assert_no_authority(r)

    def test_malformed_and_duplicate_json(self):
        for raw in (b'{"schemaVersion":2,"schemaVersion":2}', b'\xff', b'{"a":NaN}'):
            r = manifest.validate_manifest(profile(b"weights"), raw,
                                            expected_manifest_sha256=hashlib.sha256(raw).hexdigest())
            self.assertEqual(r["error"], "invalid_manifest_json")
            self.assert_no_authority(r)
        raw = b" " * (manifest.MAX_MANIFEST_BYTES + 1)
        self.assertEqual(manifest.validate_manifest(profile(b"weights"), raw,
                         expected_manifest_sha256=hashlib.sha256(raw).hexdigest())["error"],
                         "invalid_manifest_bytes")

    def test_reject_unsupported_formats_and_fields(self):
        for change in ({"schemaVersion": True}, {"schemaVersion": 2.0},
                       {"mediaType": "remote"}, {"remote": True}):
            r = run({**fixture(), **change})
            self.assertEqual(r["status"], "blocked")
            self.assert_no_authority(r)

    def test_reject_nonlocal_or_unsupported_descriptor_forms(self):
        for change in ({"urls": ["https://example.invalid"]}, {"from": "other:model"},
                       {"mediaType": "application/vnd.ollama.image.adapter"},
                       {"digest": "sha256:../x"}, {"size": True}, {"size": 0},
                       {"size": artifact.MAX_ARTIFACT_BYTES + 1}):
            f = fixture()
            f["layers"][0].update(change)
            r = run(f)
            self.assertEqual(r["error"], "unsupported_layer_descriptor")
            self.assert_no_authority(r)

    def test_single_model_duplicate_and_total_size(self):
        f = fixture()
        f["layers"].append(descriptor(manifest.MODEL_TYPE, b"other"))
        self.assertEqual(run(f)["error"], "single_model_layer_required")
        f = fixture()
        f["layers"].append(dict(f["layers"][1]))
        self.assertEqual(run(f)["error"], "duplicate_blob_digest")
        f = fixture()
        f["layers"][0]["size"] = artifact.MAX_ARTIFACT_BYTES
        self.assertEqual(run(f)["error"], "manifest_total_size_exceeded")
        f = fixture()
        f["layers"] = []
        self.assertEqual(run(f)["error"], "invalid_layer_count")

    def test_config_descriptor_and_metadata_bounds(self):
        f = fixture()
        f["config"]["size"] = manifest.MAX_METADATA_BYTES + 1
        self.assertEqual(run(f)["error"], "invalid_config_descriptor")
        f = fixture()
        f["layers"][1]["size"] = manifest.MAX_METADATA_BYTES + 1
        self.assertEqual(run(f)["error"], "unsupported_layer_descriptor")

    def test_singleton_metadata_and_distinct_license_layers(self):
        for kind in manifest.METADATA_TYPES - {"application/vnd.ollama.image.license"}:
            f = fixture()
            f["layers"].extend([descriptor(kind, b"one"), descriptor(kind, b"two")])
            r = run(f)
            self.assertEqual(r["error"], "duplicate_metadata_type")
            self.assertFalse(r["manifest_validated"])
            self.assertIsNone(r["descriptors"])
            self.assert_no_authority(r)
        f = fixture()
        f["layers"].append(descriptor("application/vnd.ollama.image.license", b"second license"))
        self.assertEqual(run(f)["status"], "manifest_validated")

    def test_layer_limit_and_missing_model(self):
        f = fixture()
        f["layers"].extend(descriptor("application/vnd.ollama.image.license",
                                      str(i).encode()) for i in range(manifest.MAX_LAYERS - 2))
        self.assertEqual(len(f["layers"]), manifest.MAX_LAYERS)
        self.assertEqual(run(f)["status"], "manifest_validated")
        f["layers"].append(descriptor("application/vnd.ollama.image.license", b"extra"))
        self.assertEqual(run(f)["error"], "invalid_layer_count")
        f = fixture()
        f["layers"].pop(0)
        self.assertEqual(run(f)["error"], "single_model_layer_required")

    def test_exact_byte_limit_and_deep_json(self):
        raw = json.dumps(fixture()).encode()
        raw += b" " * (manifest.MAX_MANIFEST_BYTES - len(raw))
        r = manifest.validate_manifest(profile(b"weights"), raw,
                                        expected_manifest_sha256=hashlib.sha256(raw).hexdigest())
        self.assertEqual(r["status"], "manifest_validated")
        raw = b"[" * 5000 + b"]" * 5000
        r = manifest.validate_manifest(profile(b"weights"), raw,
                                        expected_manifest_sha256=hashlib.sha256(raw).hexdigest())
        self.assertEqual(r["error"], "invalid_manifest_json")
        self.assert_no_authority(r)

    def test_nesting_bound_ignores_quoted_brackets_and_escapes(self):
        raw = json.dumps({"text": '["\\' * 100}).encode()
        self.assertTrue(manifest._bounded_nesting(raw))
        for depth in (manifest.MAX_JSON_DEPTH, manifest.MAX_JSON_DEPTH + 1):
            raw = b"[" * depth + b"]" * depth
            self.assertEqual(manifest._bounded_nesting(raw),
                             depth == manifest.MAX_JSON_DEPTH)
        raw = b'{"a":' + b"[" * manifest.MAX_JSON_DEPTH + b"]" * manifest.MAX_JSON_DEPTH + b"}"
        self.assertFalse(manifest._bounded_nesting(raw))

