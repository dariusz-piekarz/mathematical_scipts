"""Synthetic local files; never install or invoke a model."""
import hashlib
import json
import os
import tempfile
import unittest
from contextlib import ExitStack
from unittest.mock import patch

from backend import lean_local_blobs as blobs
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_manifest import fixture


class LocalBlobTests(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.directory = self.stack.enter_context(tempfile.TemporaryDirectory())
        self.raw = json.dumps(fixture()).encode()
        self.pin = hashlib.sha256(self.raw).hexdigest()
        self.fds = {}
        self.paths = {}
        for data in (b"config", b"weights", b"license"):
            digest = hashlib.sha256(data).hexdigest()
            path = os.path.join(self.directory, digest)
            with open(path, "wb") as stream:
                stream.write(data)
            stream = self.stack.enter_context(open(path, "rb", buffering=0))
            self.fds[digest] = stream.fileno()
            self.paths[digest] = path

    def verify(self, fds=None):
        r = blobs.verify_manifest_blobs(profile(b"weights"), self.raw,
                                        expected_manifest_sha256=self.pin,
                                        descriptors=self.fds if fds is None else fds)
        for key in ("model_verified", "runtime_verified", "license_verified",
                    "limits_enforced", "offline_verified", "transport_available",
                    "available", "model_called", "automatic_fallback",
                    "external_transfer_allowed", "execution_allowed", "certificate"):
            self.assertIs(r[key], False, key)
        if r["status"] == "blocked":
            self.assertFalse(r["blobs_integrity_verified"])
            self.assertFalse(r["artifact_integrity_verified"])
            self.assertEqual(r["verified_blob_count"], 0)
            self.assertEqual(r["verified_bytes"], 0)
        return r

    def test_all_blobs_verified_and_descriptors_remain_open(self):
        r = self.verify()
        self.assertEqual(r["status"], "blobs_integrity_verified")
        self.assertEqual(r["verified_blob_count"], 3)
        self.assertEqual(r["verified_bytes"], 20)
        self.assertTrue(r["artifact_integrity_verified"])
        for fd in self.fds.values():
            self.assertEqual(os.lseek(fd, 0, os.SEEK_CUR), os.fstat(fd).st_size)

    def test_inventory_and_descriptor_types(self):
        self.assertEqual(self.verify({})["error"], "descriptor_inventory_mismatch")
        fds = dict(self.fds)
        fds["extra"] = 0
        self.assertEqual(self.verify(fds)["error"], "descriptor_inventory_mismatch")
        fds = dict(self.fds)
        fds[next(iter(fds))] = True
        self.assertEqual(self.verify(fds)["error"], "invalid_descriptor")
        fds = {key: next(iter(self.fds.values())) for key in self.fds}
        self.assertEqual(self.verify(fds)["error"], "duplicate_descriptor")

    def test_size_and_offset_checked_before_reads(self):
        digest = hashlib.sha256(b"license").hexdigest()
        fd = self.fds[digest]
        os.lseek(fd, 1, os.SEEK_SET)
        self.assertEqual(self.verify()["error"], "descriptor_not_at_start")
        os.lseek(fd, 0, os.SEEK_SET)
        with open(self.paths[digest], "ab") as stream:
            stream.write(b"x")
        self.assertEqual(self.verify()["error"], "blob_size_mismatch")
        self.assertTrue(all(os.lseek(x, 0, os.SEEK_CUR) == 0 for x in self.fds.values()))

    def test_metadata_digest_mismatch_blocks_entire_inventory(self):
        digest = hashlib.sha256(b"license").hexdigest()
        with open(self.paths[digest], "wb") as stream:
            stream.write(b"changed")
        self.assertEqual(self.verify()["error"], "blob_digest_mismatch")

    def test_invalid_manifest_pin_and_io_error(self):
        pin = self.pin
        self.pin = "0" * 64
        self.assertEqual(self.verify()["error"], "manifest_invalid")
        self.pin = pin
        with patch.object(blobs.os, "read", side_effect=OSError("fixture")):
            self.assertEqual(self.verify()["error"], "blob_io_error")

    def test_shared_deadline(self):
        with patch.object(blobs.time, "monotonic", side_effect=[0, 121]):
            self.assertEqual(self.verify()["error"], "blob_timeout")

    def test_recheck_previously_read_file(self):
        first = hashlib.sha256(b"config").hexdigest()
        last = self.fds[hashlib.sha256(b"license").hexdigest()]
        read = os.read
        changed = False

        def mutate(fd, count):
            nonlocal changed
            if fd == last and not changed:
                with open(self.paths[first], "ab") as stream:
                    stream.write(b"x")
                changed = True
            return read(fd, count)

        with patch.object(blobs.os, "read", side_effect=mutate):
            self.assertEqual(self.verify()["error"], "blob_changed")

    def test_duplicate_file_identity_even_with_distinct_descriptors(self):
        weights = hashlib.sha256(b"weights").hexdigest()
        license = hashlib.sha256(b"license").hexdigest()
        alias = self.stack.enter_context(open(self.paths[weights], "rb", buffering=0))
        fds = dict(self.fds)
        fds[license] = alias.fileno()
        self.assertEqual(self.verify(fds)["error"], "duplicate_file_identity")

    def test_nonregular_descriptor_rejected_without_read(self):
        read_fd, write_fd = os.pipe()
        try:
            fds = dict(self.fds)
            fds[hashlib.sha256(b"config").hexdigest()] = read_fd
            with patch.object(blobs.os, "read", side_effect=AssertionError("unexpected read")):
                self.assertEqual(self.verify(fds)["error"], "not_regular_file")
        finally:
            os.close(read_fd)
            os.close(write_fd)

    def test_eof_probe_detects_growth(self):
        last_digest = hashlib.sha256(b"license").hexdigest()
        last_fd = self.fds[last_digest]
        read = os.read

        def grow(fd, count):
            chunk = read(fd, count)
            if fd == last_fd and count == len(b"license"):
                with open(self.paths[last_digest], "ab") as stream:
                    stream.write(b"x")
            return chunk

        with patch.object(blobs.os, "read", side_effect=grow):
            self.assertEqual(self.verify()["error"], "blob_changed")

    def test_deadline_after_final_metadata_check(self):
        original = os.fstat
        calls = 0
        expired = False

        def fstat(fd):
            nonlocal calls, expired
            calls += 1
            result = original(fd)
            if calls == 2 * len(self.fds):
                expired = True
            return result

        with patch.object(blobs.os, "fstat", side_effect=fstat), \
                patch.object(blobs.time, "monotonic", side_effect=lambda: 121 if expired else 0):
            self.assertEqual(self.verify()["error"], "blob_timeout")

    def test_short_read_does_not_authorize_partial_inventory(self):
        with patch.object(blobs.os, "read", return_value=b""):
            self.assertEqual(self.verify()["error"], "blob_truncated")

