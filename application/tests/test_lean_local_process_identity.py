"""Real Linux self-process executable observations, not Ollama inference."""
import hashlib
import os
import sys
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from backend import lean_local_process_identity as identity
from tests.test_lean_local_artifact import profile


class ProcessIdentityTests(unittest.TestCase):
    def verify(self, **kwargs):
        options = {"pid": os.getpid(), "expected_runtime_sha256": "0" * 64}
        options.update(kwargs)
        raw = options.pop("raw_profile", profile(b"weights"))
        result = identity.verify_process_executable(raw, **options)
        for flag in ("runtime_verified", "runtime_version_verified",
                     "model_verified", "license_verified", "limits_enforced",
                     "offline_verified", "transport_available", "available",
                     "model_called", "automatic_fallback", "external_transfer_allowed",
                     "execution_allowed", "certificate"):
            self.assertIs(result[flag], False, flag)
        self.assertEqual(result["external_cost_minor_units"], 0)
        if result["status"] == "blocked":
            self.assertIs(result["process_executable_snapshot_verified"], False)
            self.assertIsNone(result["process_executable_sha256"])
            self.assertIsNone(result["process_executable_file_identity"])
        return result

    def test_invalid_inputs(self):
        for pid in (True, 0, -1, 2**31, "1"):
            with self.subTest(pid=pid):
                self.assertEqual(self.verify(pid=pid)["error"], "invalid_process_id")
        self.assertEqual(self.verify(raw_profile=b"{}")["error"], "profile_invalid")
        self.assertEqual(self.verify(expected_runtime_sha256=None)["error"],
                         "runtime_digest_required")

    def test_unsupported_platform_blocks_before_io(self):
        with patch.object(identity, "supported", return_value=False), \
             patch.object(identity.os, "open") as opener:
            self.assertEqual(self.verify()["error"], "process_platform_unsupported")
            opener.assert_not_called()

    def test_shared_deadline_is_passed_to_binary_verifier(self):
        if sys.platform != "linux":
            self.assertEqual(self.verify()["error"], "process_platform_unsupported")
            return
        self.assertTrue(identity.supported())
        with patch.object(identity.time, "monotonic", return_value=10), \
             patch.object(identity.binary, "verify_runtime_binary",
                          return_value={"status": "blocked", "error": "runtime_binary_timeout"}) as check:
            self.assertEqual(self.verify()["error"], "process_snapshot_timeout")
            self.assertEqual(check.call_args.kwargs["outer_deadline"], 130)

    def test_real_child_exit_during_observation(self):
        if sys.platform != "linux":
            self.assertEqual(self.verify()["error"], "process_platform_unsupported")
            return
        self.assertTrue(identity.supported())
        with open("/proc/self/exe", "rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        real_verify = identity.binary.verify_runtime_binary
        with subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.buffer.read()"],
                              stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL) as child:
            try:
                def verify_then_exit(*args, **kwargs):
                    result = real_verify(*args, **kwargs)
                    self.assertEqual(result["status"], "runtime_binary_integrity_verified")
                    child.terminate()
                    child.wait(timeout=5)
                    return result

                with patch.object(identity.binary, "verify_runtime_binary",
                                  side_effect=verify_then_exit):
                    self.assertEqual(self.verify(pid=child.pid, expected_runtime_sha256=digest)["error"],
                                     "process_exited")
            finally:
                if child.poll() is None:
                    child.kill()
                    child.wait(timeout=5)

    def test_native_process_snapshot_and_negative_controls(self):
        if sys.platform != "linux":
            self.assertEqual(self.verify()["error"], "process_platform_unsupported")
            return
        self.assertTrue(identity.supported(), "Linux CI must provide pidfd/procfs")
        with open("/proc/self/exe", "rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        size = os.stat("/proc/self/exe").st_size
        with self.subTest(case="real executable"):
            result = self.verify(expected_runtime_sha256=digest)
            self.assertEqual(result["status"], "process_executable_snapshot_verified")
            self.assertEqual(result["process_executable_sha256"], digest)
            self.assertEqual(result["process_executable_bytes"], size)
            self.assertEqual(result["process_executable_file_identity"],
                             identity.artifact._snapshot(os.stat("/proc/self/exe")))
        with self.subTest(case="wrong pin"):
            self.assertEqual(self.verify()["error"], "runtime_binary_digest_mismatch")
        with self.subTest(case="exit during observation"):
            with patch.object(identity, "_exited", side_effect=[False, False, True]):
                self.assertEqual(self.verify(expected_runtime_sha256=digest)["error"],
                                 "process_exited")
        with self.subTest(case="executable identity changed"):
            real_open = identity._open_exe
            with tempfile.TemporaryFile() as alternative:
                alternative.write(b"other executable")
                alternative.flush()
                calls = 0

                def switched(directory):
                    nonlocal calls
                    calls += 1
                    return real_open(directory) if calls == 1 else os.dup(alternative.fileno())

                with patch.object(identity, "_open_exe", side_effect=switched):
                    self.assertEqual(self.verify(expected_runtime_sha256=digest)["error"],
                                     "process_executable_changed")

    def test_outer_deadline_before_pidfd(self):
        if sys.platform != "linux":
            self.assertEqual(self.verify()["error"], "process_platform_unsupported")
            return
        with patch.object(identity.os, "pidfd_open") as opener:
            for bad in (True, "1", float("nan"), float("inf"), 10**400):
                self.assertEqual(self.verify(outer_deadline=bad)["error"], "invalid_deadline")
            self.assertEqual(self.verify(outer_deadline=0)["error"], "process_snapshot_timeout")
            opener.assert_not_called()
