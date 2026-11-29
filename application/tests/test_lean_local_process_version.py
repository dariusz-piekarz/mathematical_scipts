"""Native process observation with a synthetic TCP server; no Ollama."""
import hashlib
import os
from pathlib import Path
import socket
import subprocess
import sys
import threading
import time
import unittest
from unittest.mock import patch

from backend import lean_local_process_version as observe
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_version_transport import reply


class ProcessVersionTests(unittest.TestCase):
    def exchange(self, *, pid=None, digest=None, after_reply=None, outer_deadline=None,
                 host_netns_fd=None, runtime_netns_fd=None, memory_group_path=None):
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
                        expected_runtime_sha256="0" * 64 if digest is None else digest,
                        outer_deadline=outer_deadline, host_netns_fd=host_netns_fd,
                        runtime_netns_fd=runtime_netns_fd, memory_group_path=memory_group_path)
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
            self.assertFalse(result["network_namespace_observed_across_exchange"])
            self.assertIsNone(result["network_namespace_identity"])
            self.assertFalse(result["memory_group_observed_across_exchange"])
            self.assertIsNone(result["memory_group_identity"])
            self.assertIsNone(result["memory_limit_bytes"])
            self.assertIsNone(result["cpu_quota_us"])
            self.assertIsNone(result["cpu_period_us"])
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

    def test_supervisor_deadline_rejects_before_http(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        for value, expected in ((True, "invalid_deadline"), ("bad", "invalid_deadline"),
                                (float("inf"), "invalid_deadline"),
                                (float("nan"), "invalid_deadline"),
                                (10**1000, "invalid_deadline"),
                                (time.monotonic() - 1, "process_version_timeout")):
            with self.subTest(value=value), patch.object(observe.os, "pidfd_open") as open_pid:
                result, requests = self.exchange(outer_deadline=value)
                self.assertEqual(result["error"], expected)
                self.assertEqual(requests, [b""])
                open_pid.assert_not_called()

    def test_supervisor_deadline_is_shared_and_never_extends_profile(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        digest = self.digest()
        for requested_budget in (30, 600):
            with self.subTest(requested_budget=requested_budget):
                start = time.monotonic()
                outer = start + requested_budget
                with patch.object(observe.identity, "verify_process_executable",
                                  wraps=observe.identity.verify_process_executable) as binary, \
                     patch.object(observe.peer, "observe_tcp_peer",
                                  wraps=observe.peer.observe_tcp_peer) as peer, \
                     patch.object(observe.wire, "read_connected_version",
                                  wraps=observe.wire.read_connected_version) as wire:
                    result, requests = self.exchange(digest=digest, outer_deadline=outer)
                self.assertEqual(result["status"], "version_reply_with_process_observation")
                self.assertEqual(requests, [observe.wire._REQUEST])
                self.assertEqual(binary.call_count, 2)
                self.assertEqual(peer.call_count, 1)
                self.assertEqual(wire.call_count, 1)
                deadlines = [call.kwargs["outer_deadline"] for call in binary.call_args_list]
                deadlines += [peer.call_args.kwargs["outer_deadline"],
                              wire.call_args.kwargs["outer_deadline"]]
                self.assertEqual(len(set(deadlines)), 1)
                self.assertLessEqual(deadlines[0], outer)
                if requested_budget == 30:
                    self.assertEqual(deadlines[0], outer)
                else:
                    self.assertGreaterEqual(deadlines[0], start + 120)
                    self.assertLessEqual(deadlines[0], time.monotonic() + 120)

    def test_namespace_pair_is_required_and_same_namespace_blocks_http(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        with open("/proc/self/ns/net", "rb") as namespace:
            fd = namespace.fileno()
            for other, expected in ((None, "namespace_descriptor_required"),
                                    (fd, "namespace_not_separate")):
                with self.subTest(other=other):
                    result, requests = self.exchange(digest=self.digest(), host_netns_fd=fd,
                                                     runtime_netns_fd=other)
                    self.assertEqual(result["error"], expected)
                    self.assertEqual(requests, [b""])
            self.assertFalse(namespace.closed)

    def test_namespace_after_http_failure_suppresses_evidence(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        # Synthetic namespace result only; HTTP and executable sampling are real.
        # Native namespace integration is covered separately in the CI fixture.
        for final, error in (({"status": "blocked", "error": "namespace_process_mismatch"},
                              "namespace_process_mismatch"),
                             ({"status": "network_namespace_snapshot_observed",
                               "network_namespace_identity": (1, 3)}, "namespace_snapshot_changed")):
            with self.subTest(error=error), open("/proc/self/ns/net", "rb") as ns:
                initial = {"status": "network_namespace_snapshot_observed",
                           "network_namespace_identity": (1, 2)}
                with patch.object(observe.network, "observe_network_namespace",
                                  side_effect=[initial, final]) as sample:
                    outer = time.monotonic() + 30
                    result, requests = self.exchange(digest=self.digest(), outer_deadline=outer,
                                                     host_netns_fd=ns.fileno(),
                                                     runtime_netns_fd=ns.fileno())
                self.assertEqual(result["error"], error)
                self.assertEqual(requests, [observe.wire._REQUEST])
                self.assertEqual(sample.call_count, 2)
                self.assertEqual([x.kwargs["outer_deadline"] for x in sample.call_args_list],
                                 [outer, outer])

    def test_memory_snapshot_before_and_after_http(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        group = Path("/fixture/matlib-lean-test")
        initial = {"status": "memory_group_snapshot_observed",
                   "memory_group_identity": (1, 2), "memory_limit_bytes": 8192 * 1024**2,
                   "cpu_quota_us": 400000, "cpu_period_us": 100000}
        rejected = {"status": "blocked", "error": "memory_group_membership_mismatch"}
        changed = {**initial, "memory_group_identity": (1, 3)}
        for samples, expected, sent in (
                ([rejected], "memory_group_membership_mismatch", b""),
                ([initial, rejected], "memory_group_membership_mismatch", observe.wire._REQUEST),
                ([initial, changed], "memory_group_snapshot_changed", observe.wire._REQUEST),
                ([initial, {**initial, "memory_limit_bytes": 512}], "memory_group_snapshot_changed",
                 observe.wire._REQUEST),
                ([initial, {**initial, "cpu_quota_us": 200000}], "memory_group_snapshot_changed",
                 observe.wire._REQUEST),
                ([initial, {**initial, "cpu_period_us": 50000}], "memory_group_snapshot_changed",
                 observe.wire._REQUEST),
                ([initial, {"status": "blocked", "error": "cpu_group_control_mismatch"}],
                 "cpu_group_control_mismatch", observe.wire._REQUEST),
                ([initial, initial], "runtime_attestation_required", observe.wire._REQUEST)):
            with self.subTest(expected=expected, samples=samples):
                deadline = time.monotonic() + 30
                with patch.object(observe.cgroup, "observe_process_memory_group",
                                  side_effect=samples) as sample:
                    result, requests = self.exchange(digest=self.digest(), outer_deadline=deadline,
                                                     memory_group_path=group)
                self.assertEqual(result["error"], expected)
                self.assertEqual(requests, [sent])
                self.assertEqual(sample.call_count, len(samples))
                for call in sample.call_args_list:
                    self.assertEqual(call.args, (os.getpid(), group, 8192))
                    self.assertEqual(call.kwargs["cpu_equivalents"], 4)
                    self.assertEqual(call.kwargs["outer_deadline"], deadline)
                if expected == "runtime_attestation_required":
                    self.assertTrue(result["memory_group_observed_across_exchange"])
                    self.assertEqual(result["memory_group_identity"], (1, 2))
                    self.assertEqual(result["memory_limit_bytes"], 8192 * 1024**2)
                    self.assertEqual((result["cpu_quota_us"], result["cpu_period_us"]),
                                     (400000, 100000))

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

    def test_separate_process_holds_real_tcp_peer(self):
        if sys.platform != "linux":
            self.assertEqual(self.exchange()[0]["error"], "process_platform_unsupported")
            return
        # The child owns the accepted descriptor. A private control channel
        # keeps it alive after TCP EOF until the supervisor finishes sampling.
        script = """
import socket, sys
with socket.socket(fileno=int(sys.argv[1])) as listener, socket.socket(fileno=int(sys.argv[2])) as control:
    listener.settimeout(5)
    control.settimeout(10)
    with listener.accept()[0] as connection:
        connection.settimeout(5)
        control.sendall(b'R')
        request = bytearray()
        while len(request) <= 1024 and b'\\r\\n\\r\\n' not in request:
            chunk = connection.recv(1024)
            if not chunk:
                raise RuntimeError('request truncated')
            request.extend(chunk)
        if bytes(request) != bytes.fromhex(sys.argv[3]):
            raise RuntimeError('unexpected request')
        connection.sendall(bytes.fromhex(sys.argv[4]))
        connection.shutdown(socket.SHUT_WR)
        if control.recv(1) != b'Q':
            raise RuntimeError('missing completion signal')
"""
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen(1)
            port = listener.getsockname()[1]
            control, inherited = socket.socketpair()
            with control, inherited:
                control.settimeout(5)
                with subprocess.Popen(
                    [sys.executable, "-c", script, str(listener.fileno()),
                     str(inherited.fileno()), observe.wire._REQUEST.hex(), reply().hex()],
                    pass_fds=(listener.fileno(), inherited.fileno()),
                    stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                ) as child:
                    inherited.close()
                    try:
                        with socket.create_connection(("127.0.0.1", port), timeout=5) as conn:
                            self.assertEqual(control.recv(1), b"R")
                            with patch.object(observe.wire, "_PORT", port):
                                result = observe.observe_version(
                                    profile(b"weights"), conn, pid=child.pid,
                                    expected_runtime_sha256=self.digest())
                            self.assertEqual(conn.fileno(), -1)
                            self.assertEqual(result["status"], "version_reply_with_process_observation")
                            self.assertTrue(result["peer_descriptor_observed_before_exchange"])
                            self.assertGreater(result["peer_socket_inode"], 0)
                            self.assertEqual(result["reported_version"], "0.1.2")
                            for flag in ("peer_process_bound", "runtime_verified",
                                         "runtime_version_verified", "available",
                                         "execution_allowed", "model_called", "certificate"):
                                self.assertIs(result[flag], False, flag)
                        control.sendall(b"Q")
                        _, stderr = child.communicate(timeout=5)
                        self.assertEqual(child.returncode, 0, stderr)
                    finally:
                        if child.poll() is None:
                            child.kill()
                            child.wait(timeout=5)
