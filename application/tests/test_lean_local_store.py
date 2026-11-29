"""Synthetic local legacy store; never download or run a model."""
import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from backend import lean_local_store as store
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_manifest import fixture


class StorePlatformTests(unittest.TestCase):
    def test_unsupported_platform_fails_closed(self):
        with patch.object(store.sys, "platform", "win32"):
            r = store.verify_store(profile(b"weights"), expected_manifest_sha256="0" * 64, root_fd=0)
        self.assertEqual(r["error"], "store_platform_unsupported")
        self.assertFalse(r["execution_allowed"])
        self.assertFalse(r["store_snapshot_verified"])


@unittest.skipUnless(store.supported(), "requires Linux dir_fd and no-follow support")
class LocalStoreTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.parent = self.root / "manifests" / "registry.ollama.ai" / "library" / "fixture"
        self.parent.mkdir(parents=True)
        self.manifest_path = self.parent / "q4"
        raw = json.dumps(fixture()).encode()
        self.manifest_path.write_bytes(raw)
        self.pin = hashlib.sha256(raw).hexdigest()
        self.blob_dir = self.root / "blobs"
        self.blob_dir.mkdir()
        for data in (b"config", b"weights", b"license"):
            (self.blob_dir / ("sha256-" + hashlib.sha256(data).hexdigest())).write_bytes(data)
        self.fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY)
        self.addCleanup(os.close, self.fd)

    def verify(self, raw=None, **kwargs):
        r = store.verify_store(profile(b"weights") if raw is None else raw,
                               expected_manifest_sha256=kwargs.get("pin", self.pin),
                               root_fd=kwargs.get("fd", self.fd))
        for flag in ("model_verified", "runtime_verified", "license_verified",
                     "offline_verified", "limits_enforced", "available", "model_called",
                     "execution_allowed", "certificate", "external_transfer_allowed",
                     "automatic_fallback", "transport_available"):
            self.assertFalse(r[flag], flag)
        if r["status"] == "blocked":
            self.assertFalse(r["store_snapshot_verified"])
            self.assertEqual(r["verified_blob_count"], 0)
        return r

    def test_complete_snapshot_and_root_descriptor_remains_open(self):
        r = self.verify()
        self.assertEqual(r["status"], "store_snapshot_verified")
        self.assertEqual(r["verified_blob_count"], 3)
        self.assertEqual(r["verified_bytes"], 20)
        self.assertTrue(os.fstat(self.fd).st_ino)

    def test_pin_and_missing_blob(self):
        self.assertEqual(self.verify(pin="0" * 64)["error"], "manifest_invalid")
        (self.blob_dir / ("sha256-" + hashlib.sha256(b"license").hexdigest())).unlink()
        self.assertEqual(self.verify()["error"], "store_io_error")

    def test_manifest_symlink_and_hardlink_rejected(self):
        outside = self.root / "copy"
        self.manifest_path.rename(outside)
        self.manifest_path.symlink_to(outside)
        self.assertEqual(self.verify()["error"], "store_io_error")
        self.manifest_path.unlink()
        os.link(outside, self.manifest_path)
        self.assertEqual(self.verify()["error"], "store_io_error")

    def test_directory_symlink_rejected(self):
        saved = self.root / "saved"
        self.parent.rename(saved)
        self.parent.symlink_to(saved, target_is_directory=True)
        self.assertEqual(self.verify()["error"], "store_io_error")

    def test_blob_symlink_and_fifo_rejected(self):
        path = self.blob_dir / ("sha256-" + hashlib.sha256(b"weights").hexdigest())
        target = self.root / "outside"
        path.rename(target)
        path.symlink_to(target)
        self.assertEqual(self.verify()["error"], "store_io_error")
        path.unlink()
        os.mkfifo(path)
        self.assertEqual(self.verify()["error"], "store_io_error")

    def test_invalid_root_and_unrecognized_name(self):
        self.assertEqual(self.verify(fd=True)["error"], "invalid_root_descriptor")
        with self.manifest_path.open("rb") as stream:
            self.assertEqual(self.verify(fd=stream.fileno())["error"], "root_not_directory")
        raw = json.loads(profile(b"weights"))
        raw["model"] = "Fixture:q4"
        self.assertEqual(self.verify(json.dumps(raw).encode())["error"], "unsupported_store_model_name")

    def test_outer_deadline_is_propagated(self):
        original = store.blobs.verify_manifest_blobs
        with patch.object(store.blobs, "verify_manifest_blobs", wraps=original) as spy:
            self.assertEqual(self.verify()["status"], "store_snapshot_verified")
        self.assertIn("outer_deadline", spy.call_args.kwargs)

    def test_blob_timeout_uses_store_diagnostic(self):
        with patch.object(store.blobs, "verify_manifest_blobs",
                          return_value={"status": "blocked", "error": "blob_timeout"}):
            self.assertEqual(self.verify()["error"], "store_timeout")

    def test_replaced_blob_path_rejected_after_hashing(self):
        original = store.blobs.verify_manifest_blobs
        path = self.blob_dir / ("sha256-" + hashlib.sha256(b"weights").hexdigest())

        def replace(*args, **kwargs):
            result = original(*args, **kwargs)
            path.rename(self.root / "old-weights")
            path.write_bytes(b"weights")
            return result

        with patch.object(store.blobs, "verify_manifest_blobs", side_effect=replace):
            self.assertEqual(self.verify()["error"], "store_blob_changed")

    def test_replaced_directory_rejected_after_hashing(self):
        original = store.blobs.verify_manifest_blobs

        def replace(*args, **kwargs):
            result = original(*args, **kwargs)
            self.blob_dir.rename(self.root / "old-blobs")
            self.blob_dir.mkdir()
            return result

        with patch.object(store.blobs, "verify_manifest_blobs", side_effect=replace):
            self.assertEqual(self.verify()["error"], "store_directory_changed")

