"""Real loopback TCP observations, no Ollama or model."""
import os
import socket
import subprocess
import sys
import unittest
from unittest.mock import patch

from backend import lean_local_tcp_peer as peer
from tests.test_lean_local_artifact import profile


class TcpPeerTests(unittest.TestCase):
    def observe(self, connection, pid, **kwargs):
        result = peer.observe_tcp_peer(profile(b"weights"), connection, pid=pid, **kwargs)
        for flag in ("peer_process_bound", "runtime_verified", "runtime_version_verified",
                     "model_verified", "license_verified", "limits_enforced",
                     "offline_verified", "transport_available", "available",
                     "model_called", "automatic_fallback", "external_transfer_allowed",
                     "execution_allowed", "certificate"):
            self.assertIs(result[flag], False, flag)
        if result["status"] == "blocked":
            self.assertFalse(result["peer_descriptor_observed"])
            self.assertIsNone(result["peer_socket_inode"])
        return result

    def test_native_peer_descriptor_and_wrong_pid(self):
        if sys.platform != "linux":
            with socket.socket() as connection:
                self.assertEqual(self.observe(connection, os.getpid())["error"],
                                 "peer_platform_unsupported")
            return
        self.assertTrue(peer.identity.supported())
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen(1)
            port = listener.getsockname()[1]
            with socket.create_connection(("127.0.0.1", port), timeout=5) as client:
                accepted, _ = listener.accept()
                with accepted, patch.object(peer.wire, "_PORT", port):
                    result = self.observe(client, os.getpid())
                    self.assertEqual(result["status"], "peer_descriptor_snapshot_observed")
                    self.assertEqual(result["peer_socket_inode"],
                                     os.fstat(accepted.fileno()).st_ino)
                    with subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.buffer.read()"],
                                          stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                                          stderr=subprocess.DEVNULL) as child:
                        try:
                            result = self.observe(client, child.pid)
                            self.assertEqual(result["error"], "peer_descriptor_not_found")
                        finally:
                            child.terminate()
                            child.wait(timeout=5)
                    self.assertGreaterEqual(client.fileno(), 0)

    def test_invalid_pid_and_unsupported_platform(self):
        with socket.socket() as connection:
            self.assertEqual(self.observe(connection, True)["error"], "invalid_process_id")
            with patch.object(peer.identity, "supported", return_value=False):
                self.assertEqual(self.observe(connection, os.getpid())["error"],
                                 "peer_platform_unsupported")

    def test_table_requires_both_unique_established_rows(self):
        def row(a, b, state, inode):
            return b"0: " + a + b" " + b + b" " + state + b" 0 0 0 0 0 " + inode + b"\n"
        a, b = b"0100007F:AAAA", b"0100007F:BBBB"
        client = row(a, b, b"01", b"12")
        remote = row(b, a, b"01", b"34")
        header = b"header\n"
        self.assertEqual(peer._match_rows(header + client + remote, a, b, 12), 34)
        for data in (client, remote, client + remote + remote,
                     client + row(b, a, b"01", b"0"),
                     client + row(b, a, b"06", b"34")):
            with self.subTest(data=data), self.assertRaises(peer._Rejected):
                peer._match_rows(header + data, a, b, 12)

    def test_outer_deadline_blocks_before_pidfd(self):
        if sys.platform != "linux":
            with socket.socket() as connection:
                self.assertEqual(self.observe(connection, os.getpid())["error"],
                                 "peer_platform_unsupported")
            return
        with socket.socket() as connection, patch.object(peer.os, "pidfd_open") as opener:
            for bad in (True, "1", float("nan"), float("inf"), 10**400):
                self.assertEqual(self.observe(connection, os.getpid(),
                                              outer_deadline=bad)["error"], "invalid_deadline")
            self.assertEqual(self.observe(connection, os.getpid(), outer_deadline=0)["error"],
                             "peer_snapshot_timeout")
            opener.assert_not_called()
            self.assertGreaterEqual(connection.fileno(), 0)
