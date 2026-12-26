"""Synthetic local legacy store; never download or run a model."""
import hashlib
import json
import os
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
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
                               root_fd=kwargs.get("fd", self.fd),
                               outer_deadline=kwargs.get("deadline"),
                               models_path=kwargs.get("models_path"),
                               require_read_only=kwargs.get("read_only", False))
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
        self.assertFalse(r["store_launch_path_observed"])

    def test_case_sensitive_quantization_tag_preserves_safe_component_checks(self):
        tag = "7b-instruct-q4_K_M"
        self.manifest_path.rename(self.parent / tag)
        raw = json.loads(profile(b"weights"))
        raw["model"] = "fixture:" + tag
        result = self.verify(json.dumps(raw).encode())
        self.assertEqual(result["status"], "store_snapshot_verified")
        self.assertEqual(result["verified_blob_count"], 3)
        raw["model"] = "fixture:" + tag.lower()
        self.assertEqual(self.verify(json.dumps(raw).encode())["status"], "blocked")
        for invalid in ("..", "../q4", "Q4/other", "Q4\\other", "Q4\x00", "Q4%2fother"):
            raw["model"] = "fixture:" + invalid
            with self.subTest(tag=invalid), patch.object(store, "_directory") as opened:
                self.assertEqual(self.verify(json.dumps(raw).encode())["status"], "blocked")
                opened.assert_not_called()

    def test_launch_path_binds_the_verified_root(self):
        result = self.verify(models_path=str(self.root))
        self.assertEqual(result["status"], "store_snapshot_verified")
        self.assertTrue(result["store_launch_path_observed"])
        self.assertEqual(result["manifest_sha256"], self.pin)
        self.assertTrue(os.fstat(self.fd).st_ino)

    def test_read_only_policy_rejects_writable_root(self):
        with patch.object(store.os, "fstatvfs", return_value=SimpleNamespace(f_flag=0)):
            result = self.verify(read_only=True)
        self.assertEqual(result["error"], "store_mount_writable")
        self.assertFalse(result["store_read_only_observed"])

    def test_read_only_policy_checks_files_and_rechecks_after_hashing(self):
        for lose_after_hash in (False, True):
            writable = False
            original = store.blobs.verify_manifest_blobs
            def hashed(*args, **kwargs):
                nonlocal writable
                result = original(*args, **kwargs)
                writable = True
                return result
            def flags(fd):
                # A writable file submount must fail even with a RO root.
                bad = writable if lose_after_hash else not os.path.isdir(f"/proc/self/fd/{fd}")
                return SimpleNamespace(f_flag=0 if bad else os.ST_RDONLY)
            with self.subTest(lose_after_hash=lose_after_hash), \
                    patch.object(store.os, "fstatvfs", side_effect=flags), \
                    patch.object(store.blobs, "verify_manifest_blobs", side_effect=hashed):
                result = self.verify(read_only=True)
            self.assertEqual(result["error"], "store_mount_writable")
            self.assertFalse(result["store_read_only_observed"])

    def test_read_only_evidence_requires_all_mounts_and_valid_policy(self):
        with patch.object(store.os, "fstatvfs", return_value=SimpleNamespace(f_flag=os.ST_RDONLY)):
            result = self.verify(read_only=True, models_path=str(self.root))
        self.assertEqual(result["status"], "store_snapshot_verified")
        self.assertTrue(result["store_read_only_observed"])
        for value in (1, "true", None):
            self.assertEqual(self.verify(read_only=value)["error"], "invalid_read_only_requirement")

    def test_other_root_and_symlink_launch_paths_are_rejected(self):
        other = self.root / "other"
        other.mkdir()
        self.assertEqual(self.verify(models_path=str(other))["error"], "store_launch_root_mismatch")
        alias = self.root / "alias"
        alias.symlink_to(self.root, target_is_directory=True)
        for path in (alias, alias / "other"):
            with self.subTest(path=path):
                result = self.verify(models_path=str(path))
                self.assertEqual(result["error"], "store_io_error")
                self.assertFalse(result["store_launch_path_observed"])

    def test_invalid_launch_paths_fail_before_opening_directories(self):
        for path in (True, "", "/", "relative", "//tmp/models", "/tmp/../models",
                     "/tmp/./models", "/tmp/models/", "/tmp/with\x00nul", "/" + "x" * 4096):
            with self.subTest(path=path), patch.object(store, "_directory") as opened:
                result = self.verify(models_path=path)
                self.assertEqual(result["error"], "invalid_store_launch_path")
                self.assertFalse(result["store_launch_path_observed"])
                opened.assert_not_called()

    def test_launch_path_replacement_during_hashing_is_rejected(self):
        original = store.blobs.verify_manifest_blobs
        old = self.root.with_name(self.root.name + "-old")
        # Restore the original tree before TemporaryDirectory cleanup.
        def restore():
            if old.exists():
                self.root.rmdir()
                old.rename(self.root)
        self.addCleanup(restore)

        def replace(*args, **kwargs):
            result = original(*args, **kwargs)
            self.root.rename(old)
            self.root.mkdir()
            return result

        with patch.object(store.blobs, "verify_manifest_blobs", side_effect=replace):
            result = self.verify(models_path=str(self.root))
        self.assertEqual(result["error"], "store_directory_changed")
        self.assertFalse(result["store_launch_path_observed"])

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

    def test_expired_or_invalid_outer_deadline(self):
        for deadline, error in ((time.monotonic() - 1, "store_timeout"),
                                (float("nan"), "invalid_deadline"),
                                (True, "invalid_deadline")):
            with self.subTest(deadline=deadline), patch.object(store, "_directory") as opened:
                self.assertEqual(self.verify(deadline=deadline)["error"], error)
                opened.assert_not_called()

    def test_combined_artifact_preflight(self):
        payload = b"synthetic runtime"
        path = self.root / "runtime"
        path.write_bytes(payload)
        digest = hashlib.sha256(payload).hexdigest()
        with path.open("rb") as stream:
            def preflight(pin=self.pin):
                return store.preflight_local_artifacts(
                    profile(b"weights"), runtime_fd=stream.fileno(), root_fd=self.fd,
                    expected_runtime_sha256=digest, expected_manifest_sha256=pin)
            with patch.object(store.binary, "verify_runtime_binary",
                              wraps=store.binary.verify_runtime_binary) as b, \
                 patch.object(store, "verify_store", wraps=store.verify_store) as s:
                result = preflight()
                self.assertEqual(b.call_args.kwargs["outer_deadline"],
                                 s.call_args.kwargs["outer_deadline"])
            self.assertEqual(result["status"], "artifact_preflight_observed")
            self.assertEqual(result["runtime_binary_sha256"], digest)
            self.assertEqual(result["manifest_sha256"], self.pin)
            self.assertEqual(result["verified_blob_count"], 3)
            for flag in ("available", "execution_allowed", "offline_verified",
                         "runtime_verified", "model_verified", "license_verified"):
                self.assertFalse(result[flag])
            stream.seek(0)
            rejected = preflight("0" * 64)
            self.assertEqual(rejected["status"], "blocked")
            self.assertFalse(rejected["artifact_preflight_observed"])
            self.assertIsNone(rejected["runtime_binary_sha256"])
            self.assertFalse(stream.closed)
            self.assertTrue(os.fstat(self.fd).st_ino)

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

