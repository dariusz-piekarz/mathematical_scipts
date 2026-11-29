"""Native process observation with a synthetic TCP server; no Ollama."""
import hashlib
import os
import socket
import subprocess
import sys
import threading
import unittest
from unittest.mock import patch

from backend import lean_local_process_version as observe
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_version_transport import reply


class ProcessVersionTests(unittest.TestCase):
    def exchange(self, *, pid=None, digest=None, after_reply=None):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen(1)
            listener.settimeout(5)
            port = listener.getsockname()[1]
            requests = []
            errors = []
            accepted = threading.Event()

            def serve():
                try:
                    with listener.accept()[0] as peer:
                        peer.settimeout(5)
                        accepted.set()
                        received = bytearray()
                        while b"\r\n\r\n" not in received:
                            part = peer.recv(1024)
                            if not part:
                                break
                            received.extend(part)
                        requests.append(bytes(received))
                        if received:
                            peer.sendall(reply())
                            if after_reply:
                                after_reply()
                except Exception as exc:
                    errors.append(exc)

            thread = threading.Thread(target=serve, daemon=True)
            thread.start()
            connection = socket.create_connection(("127.0.0.1", port), timeout=5)
            try:
                self.assertTrue(accepted.wait(5))
                with patch.object(observe.wire, "_PORT", port):
                    result = observe.observe_version(
                        profile(b"weights"), connection, pid=os.getpid() if pid is None else pid,
                        expected_runtime_sha256="0" * 64 if digest is None else digest)
                self.assertEqual(connection.fileno(), -1)
            finally:
                connection.close()
                thread.join(6)
            self.assertFalse(thread.is_alive())
            self.assertFalse(errors)
        for flag in ("peer_process_bound", "runtime_verified", "runtime_version_verified",
                     "model_verified", "license_verified", "limits_enforced",
                     "offline_verified", "transport_available", "available",
                     "model_called", "automatic_fallback", "external_transfer_allowed",
                     "execution_allowed", "certificate"):
            self.assertIs(result[flag], False, flag)
        if result["status"] == "blocked":
            self.assertFalse(result["process_observed_across_exchange"])
            self.assertIsNone(result["reported_version"])
            self.assertIsNone(result["version_reply_sha256"])
            self.assertFalse(result["peer_descriptor_observed_before_exchange"])
            self.assertIsNone(result["peer_socket_inode"])
        return result, requests

    def digest(self):
        with open("/proc/self/exe", "rb") as stream:
            return hashlib.file_digest(stream, "sha256").hexdigest()

    def test_wrong_pin_or_unsupported_sends_nothing(self):
        result, requests = self.exchange()
        expected = ("runtime_binary_digest_mismatch" if sys.platform == "linux"
                    else "process_platform_unsupported")
        self.assertEqual(result["error"], expected)
        self.assertEqual(requests, [b""])

    def test_real_process_observation_does_not_bind_peer(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        result, requests = self.exchange(digest=self.digest())
        self.assertEqual(result["status"], "version_reply_with_process_observation")
        self.assertTrue(result["process_observed_across_exchange"])
        self.assertTrue(result["peer_descriptor_observed_before_exchange"])
        self.assertGreater(result["peer_socket_inode"], 0)
        self.assertEqual(result["reported_version"], "0.1.2")
        self.assertEqual(requests, [observe.wire._REQUEST])

    def test_unrelated_live_child_blocks_before_http(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        with subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.buffer.read()"],
                              stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL) as child:
            try:
                result, requests = self.exchange(pid=child.pid, digest=self.digest())
                self.assertEqual(result["error"], "peer_descriptor_not_found")
                self.assertEqual(requests, [b""])
            finally:
                if child.poll() is None:
                    child.kill()
                    child.wait(timeout=5)

    def test_equal_bytes_but_different_file_identity_suppresses_reply(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        original = observe.identity.verify_process_executable
        calls = 0

        def changed(*args, **kwargs):
            nonlocal calls
            result = original(*args, **kwargs)
            calls += 1
            if calls == 2:
                self.assertEqual(result["status"], "process_executable_snapshot_verified")
                dev, ino, *rest = result["process_executable_file_identity"]
                result["process_executable_file_identity"] = (dev, ino + 1, *rest)
            return result

        with patch.object(observe.identity, "verify_process_executable",
                          side_effect=changed):
            result, requests = self.exchange(digest=self.digest())
        self.assertEqual(calls, 2)
        self.assertEqual(requests, [observe.wire._REQUEST])
        self.assertEqual(result["error"], "process_executable_changed")

    def test_failed_second_snapshot_suppresses_reply(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        original = observe.identity.verify_process_executable
        calls = 0

        def failed(*args, **kwargs):
            nonlocal calls
            calls += 1
            if calls == 2:
                return {"status": "blocked", "error": "process_snapshot_io_error"}
            return original(*args, **kwargs)

        with patch.object(observe.identity, "verify_process_executable",
                          side_effect=failed):
            result, requests = self.exchange(digest=self.digest())
        self.assertEqual(calls, 2)
        self.assertEqual(requests, [observe.wire._REQUEST])
        self.assertEqual(result["error"], "process_snapshot_io_error")

    def test_peer_failure_blocks_before_http(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        with patch.object(observe.peer, "observe_tcp_peer",
                          return_value={"status": "blocked", "error": "peer_snapshot_changed"}) as sampled:
            result, requests = self.exchange(digest=self.digest())
            self.assertEqual(result["error"], "peer_snapshot_changed")
            self.assertEqual(requests, [b""])
            self.assertEqual(sampled.call_count, 1)
            self.assertIn("outer_deadline", sampled.call_args.kwargs)

    def test_liveness_failure_after_http_suppresses_all_evidence(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        original = observe.wire.read_connected_version
        completed = threading.Event()
        actual_exited = observe.identity._exited

        def exchange(*args, **kwargs):
            result = original(*args, **kwargs)
            self.assertEqual(result["status"], "version_reply_matches_profile")
            completed.set()
            return result

        def exited(pidfd):
            return completed.is_set() or actual_exited(pidfd)

        with patch.object(observe.wire, "read_connected_version", side_effect=exchange), \
                patch.object(observe.identity, "_exited", side_effect=exited):
            result, requests = self.exchange(digest=self.digest())
            self.assertEqual(result["error"], "process_exited")
            self.assertEqual(requests, [observe.wire._REQUEST])
