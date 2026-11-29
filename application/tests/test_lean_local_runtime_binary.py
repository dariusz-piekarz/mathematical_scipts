"""Synthetic runtime binary integrity cases; no model/runtime execution."""
import hashlib
import os
import tempfile
import sys
import unittest
from unittest.mock import patch

from backend import lean_local_runtime_binary as binary
from tests.test_lean_local_artifact import profile


class RuntimeBinaryTests(unittest.TestCase):
    def setUp(self):
        self.payload = b"synthetic executable bytes"
        self.pin = hashlib.sha256(self.payload).hexdigest()
        self.raw = profile(b"weights")
        f = tempfile.NamedTemporaryFile(delete=False)
        self.path = f.name
        self.addCleanup(os.unlink, f.name)
        with f:
            f.write(self.payload)
        self.fd = os.open(f.name, os.O_RDONLY | getattr(os, "O_BINARY", 0))
        self.addCleanup(os.close, self.fd)

    def verify(self, **kwargs):
        options = {"expected_runtime_sha256": self.pin, **kwargs}
        result = binary.verify_runtime_binary(self.raw, self.fd, **options)
        for flag in ("runtime_verified", "runtime_version_verified", "model_verified",
                     "license_verified", "limits_enforced", "offline_verified",
                     "transport_available", "available", "model_called",
                     "automatic_fallback", "external_transfer_allowed",
                     "execution_allowed", "certificate"):
            self.assertFalse(result[flag], flag)
        self.assertEqual(result["external_cost_minor_units"], 0)
        if result["status"] == "blocked":
            self.assertFalse(result["runtime_binary_integrity_verified"])
            self.assertIsNone(result["runtime_binary_sha256"])
        return result

    def test_exact_independent_pin_and_caller_retains_descriptor(self):
        result = self.verify()
        self.assertEqual(result["status"], "runtime_binary_integrity_verified")
        self.assertTrue(result["runtime_binary_integrity_verified"])
        self.assertEqual(result["runtime_binary_sha256"], self.pin)
        self.assertEqual(result["runtime_binary_bytes"], len(self.payload))
        self.assertEqual(result["profile_sha256"], hashlib.sha256(self.raw).hexdigest())
        self.assertEqual(os.fstat(self.fd).st_size, len(self.payload))

    def test_model_digest_is_not_runtime_pin(self):
        self.assertEqual(self.verify(expected_runtime_sha256=hashlib.sha256(b"weights").hexdigest())["error"],
                         "runtime_binary_digest_mismatch")

    def test_missing_pin_is_rejected_without_read(self):
        for pin in (None, "", "A" * 64, True):
            with self.subTest(pin=pin):
                self.assertEqual(self.verify(expected_runtime_sha256=pin)["error"], "runtime_digest_required")
                self.assertEqual(os.lseek(self.fd, 0, os.SEEK_CUR), 0)

    def test_size_bound_and_nonzero_offset(self):
        self.assertEqual(self.verify(max_bytes=1)["error"], "binary_size_out_of_bounds")
        os.lseek(self.fd, 1, os.SEEK_SET)
        self.assertEqual(self.verify()["error"], "descriptor_not_at_start")

    def test_invalid_profile_and_descriptor(self):
        self.raw = b"{}"
        self.assertEqual(self.verify()["error"], "profile_invalid")
        self.raw = profile(b"weights")
        result = binary.verify_runtime_binary(self.raw, True, expected_runtime_sha256=self.pin)
        self.assertEqual(result["error"], "invalid_descriptor")
        self.assertFalse(result["execution_allowed"])

    def test_premature_eof_and_growth_probe(self):
        with patch.object(binary.os, "read", return_value=b""):
            self.assertEqual(self.verify()["error"], "runtime_binary_truncated")
        with patch.object(binary.os, "read", side_effect=[self.payload, b"x"]):
            self.assertEqual(self.verify()["error"], "runtime_binary_changed")

    def test_deadline_before_read(self):
        with patch.object(binary.time, "monotonic", side_effect=[0, 1000]):
            self.assertEqual(self.verify()["error"], "runtime_binary_timeout")

    def test_descriptor_access_mode(self):
        if os.name == "posix":
            for mode in (os.O_WRONLY, os.O_RDWR):
                fd = os.open(self.path, mode)
                try:
                    result = binary.verify_runtime_binary(
                        self.raw, fd, expected_runtime_sha256=self.pin)
                    self.assertEqual(result["error"], "descriptor_not_read_only")
                    self.assertFalse(result["runtime_binary_integrity_verified"])
                    self.assertEqual(os.lseek(fd, 0, os.SEEK_CUR), 0)
                finally:
                    os.close(fd)
        self.assertEqual(self.verify()["status"], "runtime_binary_integrity_verified")

    def test_actual_growth_during_read(self):
        real_read = os.read

        def read_and_append(fd, count):
            chunk = real_read(fd, count)
            if chunk and count > 1:
                with open(self.path, "ab") as writer:
                    writer.write(b"x")
            return chunk

        with patch.object(binary.os, "read", side_effect=read_and_append):
            self.assertEqual(self.verify()["error"], "runtime_binary_changed")

    def test_deadline_after_final_snapshot(self):
        with patch.object(binary.time, "monotonic", side_effect=[0, 0, 0, 1000]):
            self.assertEqual(self.verify()["error"], "runtime_binary_timeout")

    def test_outer_deadline_is_shorter_and_never_extends_profile(self):
        for outer in (5, 1000):
            with self.subTest(outer=outer):
                elapsed = 6 if outer == 5 else 121
                with patch.object(binary.time, "monotonic", side_effect=[0, elapsed]):
                    self.assertEqual(self.verify(outer_deadline=outer)["error"],
                                     "runtime_binary_timeout")
                self.assertEqual(os.lseek(self.fd, 0, os.SEEK_CUR), 0)

    def test_invalid_outer_deadline_fails_before_read(self):
        for value in (True, "5", float("inf"), float("nan"), 10**400):
            with self.subTest(value=value):
                self.assertEqual(self.verify(outer_deadline=value)["error"],
                                 "invalid_deadline")
                self.assertEqual(os.lseek(self.fd, 0, os.SEEK_CUR), 0)

    def test_non_regular_file(self):
        read_fd, write_fd = os.pipe()
        try:
            result = binary.verify_runtime_binary(self.raw, read_fd, expected_runtime_sha256=self.pin)
            self.assertEqual(result["error"], "not_regular_file")
        finally:
            os.close(read_fd)
            os.close(write_fd)


    @unittest.skipUnless(sys.platform == "linux", "Linux procfs only")
    def test_exec_descriptor_inventory_rejects_inherited_pipe_and_socket(self):
        import subprocess
        import socket

        code = ("from backend import lean_local_runtime_binary as binary;"
                "print(binary._exec_descriptor_error())")
        r, w = os.pipe()
        try:
            result = subprocess.run([sys.executable, "-c", code], pass_fds=(r,),
                                    stdin=subprocess.DEVNULL, capture_output=True,
                                    text=True, timeout=5, check=True)
            self.assertEqual(result.stdout.strip(), "runtime_exec_inheritable_descriptor")
        finally:
            os.close(r)
            os.close(w)
        with socket.socket() as sock:
            result = subprocess.run([sys.executable, "-c", code], pass_fds=(sock.fileno(),),
                                    stdin=subprocess.DEVNULL, capture_output=True,
                                    text=True, timeout=5, check=True)
            self.assertEqual(result.stdout.strip(), "runtime_exec_socket_descriptor")
            result = subprocess.run([sys.executable, "-c", code], stdin=sock,
                                    capture_output=True, text=True, timeout=5, check=True)
            self.assertEqual(result.stdout.strip(), "runtime_exec_socket_descriptor")
        result = subprocess.run([sys.executable, "-c", code], stdin=subprocess.DEVNULL,
                                capture_output=True, text=True, timeout=5, check=True)
        self.assertEqual(result.stdout.strip(), "None")

    def test_exec_primitive_rejects_bad_profile_without_exec(self):
        with patch.object(binary.os, "execve") as execute:
            result = binary.exec_pinned_ollama(
                b"{}", self.fd, expected_runtime_sha256=self.pin,
                executable="/opt/atlas/ollama", models="/srv/models",
                private_home="/run/private", host_netns_fd=3, runtime_netns_fd=4,
                memory_group_path="/unused")
            self.assertEqual(result["error"], "profile_invalid")
            self.assertFalse(result["execution_allowed"])
            execute.assert_not_called()

    def test_exec_primitive_refuses_unprepared_platform_or_identity(self):
        with patch.object(binary.os, "execve") as execute, \
             patch.object(binary.sys, "platform", "win32"):
            result = binary.exec_pinned_ollama(
                self.raw, self.fd, expected_runtime_sha256=self.pin,
                executable="/opt/atlas/ollama", models="/srv/models",
                private_home="/run/private", host_netns_fd=3, runtime_netns_fd=4,
                memory_group_path="/unused")
            self.assertEqual(result["error"], "descriptor_exec_unsupported")
            self.assertFalse(result["execution_allowed"])
            execute.assert_not_called()
        if sys.platform == "linux":
            with patch.object(binary.os, "getuid", return_value=0):
                result = binary.exec_pinned_ollama(
                    self.raw, self.fd, expected_runtime_sha256=self.pin,
                    executable="/opt/atlas/ollama", models="/srv/models",
                    private_home="/run/private", host_netns_fd=3, runtime_netns_fd=4,
                    memory_group_path="/unused")
                self.assertEqual(result["error"], "runtime_exec_identity_unsafe")
                self.assertFalse(result["execution_allowed"])
