"""Offline artifact integrity tests using only synthetic local files."""
import hashlib
import json
import os
import tempfile
import unittest
from unittest.mock import patch

from backend import lean_local_artifact as artifact
from backend import lean_local_runtime as runtime


def profile(data):
    return json.dumps({
        "schema_version": 1, "runtime": "ollama", "runtime_version": "0.1.2",
        "endpoint": runtime.ENDPOINT, "model": "fixture:q4",
        "model_sha256": hashlib.sha256(data).hexdigest(),
        "license_id": "Apache-2.0",
        "limits": {"ram_mib": 8192, "cpu_threads": 4,
                   "timeout_seconds": 120, "max_input_bytes": 4096,
                   "max_output_tokens": 1024},
    }).encode("utf-8")


class LocalWeightArtifactTests(unittest.TestCase):
    def assert_no_authority(self, result):
        for key in ("model_verified", "runtime_verified", "license_verified",
                    "limits_enforced", "offline_verified", "transport_available",
                    "available", "model_called", "automatic_fallback",
                    "external_transfer_allowed", "execution_allowed", "certificate"):
            self.assertIs(result[key], False, key)
        self.assertEqual(result["external_cost_minor_units"], 0)

    def verify_file(self, data, raw, **kwargs):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "fixture.bin")
            with open(path, "wb") as stream:
                stream.write(data)
            with open(path, "rb", buffering=0) as stream:
                result = artifact.verify_weight_artifact(raw, stream.fileno(), **kwargs)
                self.assertFalse(stream.closed)
        self.assert_no_authority(result)
        return result

    def test_hash_streams_full_artifact_and_binds_profile(self):
        data = b"fixture" * (artifact.CHUNK_BYTES // 7 + 7)
        raw = profile(data)
        r = self.verify_file(data, raw, max_bytes=len(data))
        self.assertEqual(r["status"], "artifact_integrity_verified")
        self.assertIs(r["artifact_integrity_verified"], True)
        self.assertEqual(r["artifact_sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(r["profile_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(r["artifact_bytes"], len(data))

    def test_digest_mismatch_and_bounds(self):
        cases = [(b"a", profile(b"b"), {}, "artifact_digest_mismatch"),
                 (b"", profile(b""), {}, "artifact_size_out_of_bounds"),
                 (b"abc", profile(b"abc"), {"max_bytes": 2}, "artifact_size_out_of_bounds"),
                 (b"a", profile(b"a"), {"max_bytes": True}, "invalid_artifact_limit"),
                 (b"a", profile(b"a"), {"max_bytes": artifact.MAX_ARTIFACT_BYTES + 1},
                  "invalid_artifact_limit")]
        for data, raw, kwargs, error in cases:
            with self.subTest(error=error):
                r = self.verify_file(data, raw, **kwargs)
                self.assertEqual(r["error"], error)
                self.assertIs(r["artifact_integrity_verified"], False)
                self.assertIsNone(r["artifact_sha256"])

    def test_invalid_profiles_and_descriptors(self):
        for raw, fd, error in ((None, -1, "profile_invalid"),
                               (profile(b"a"), True, "invalid_descriptor"),
                               (profile(b"a"), "a", "invalid_descriptor"),
                               (profile(b"a"), -1, "invalid_descriptor"),
                               (profile(b"a"), 2**100, "artifact_io_error")):
            r = artifact.verify_weight_artifact(raw, fd)
            self.assertEqual(r["error"], error)
            self.assert_no_authority(r)
        with tempfile.TemporaryFile() as stream:
            fd = stream.fileno()
        self.assertEqual(artifact.verify_weight_artifact(profile(b"a"), fd)["error"],
                         "artifact_io_error")

    def test_pipe_rejected_before_read(self):
        read_fd, write_fd = os.pipe()
        try:
            with patch.object(artifact.os, "read", side_effect=AssertionError("read")):
                r = artifact.verify_weight_artifact(profile(b"a"), read_fd)
            self.assertEqual(r["error"], "not_regular_file")
            self.assert_no_authority(r)
        finally:
            os.close(read_fd)
            os.close(write_fd)

    def test_nonzero_offset_rejected(self):
        with tempfile.TemporaryFile() as stream:
            stream.write(b"abc")
            stream.flush()
            stream.seek(1)
            r = artifact.verify_weight_artifact(profile(b"abc"), stream.fileno())
            self.assertEqual(r["error"], "descriptor_not_at_start")
            self.assertEqual(stream.tell(), 1)
            self.assert_no_authority(r)

    def test_timeout_truncation_and_changed_metadata(self):
        raw = profile(b"abc")
        with patch.object(artifact.time, "monotonic", side_effect=[0, 120]):
            self.assertEqual(self.verify_file(b"abc", raw)["error"], "artifact_timeout")
        with patch.object(artifact.os, "read", return_value=b""):
            self.assertEqual(self.verify_file(b"abc", raw)["error"], "artifact_truncated")
        original_snapshot = artifact._snapshot
        with patch.object(artifact, "_snapshot", side_effect=lambda info:
                          original_snapshot(info)) as snapshot:
            snapshot.side_effect = [(1,), (2,)]
            self.assertEqual(self.verify_file(b"abc", raw)["error"], "artifact_changed")

    def test_no_read_on_profile_failure(self):
        with patch.object(artifact.os, "fstat", side_effect=AssertionError("stat")):
            r = artifact.verify_weight_artifact(b"invalid", 0)
        self.assertEqual(r["error"], "profile_invalid")
        self.assert_no_authority(r)

    def test_real_append_during_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "fixture.bin")
            with open(path, "wb") as stream:
                stream.write(b"abc")
            original_read = os.read
            appended = False

            def read_then_append(fd, count):
                nonlocal appended
                chunk = original_read(fd, count)
                if not appended:
                    with open(path, "ab") as writer:
                        writer.write(b"d")
                    appended = True
                return chunk

            with open(path, "rb", buffering=0) as stream:
                with patch.object(artifact.os, "read", side_effect=read_then_append):
                    r = artifact.verify_weight_artifact(profile(b"abc"), stream.fileno())
            self.assertTrue(appended)
            self.assertEqual(r["error"], "artifact_changed")
            self.assertIs(r["artifact_integrity_verified"], False)
            self.assert_no_authority(r)

    def test_deadline_after_eof_and_final_metadata(self):
        raw = profile(b"abc")
        with patch.object(artifact.time, "monotonic", side_effect=[0, 0, 0, 120]):
            r = self.verify_file(b"abc", raw)
        self.assertEqual(r["error"], "artifact_timeout")
        self.assertIs(r["artifact_integrity_verified"], False)
