"""Probe regressions with synthetic syscalls; real seccomp runs in Linux smoke."""
import errno
import threading
import unittest
from unittest.mock import Mock, patch

from scripts import lean_smoke_socket_filter as smoke


class SocketFilterProbeTests(unittest.TestCase):
    def setUp(self):
        # Windows builds can omit these APIs; only mocked probes use them.
        for name, value in (("AF_UNIX", 1), ("AF_VSOCK", 40), ("socketpair", Mock())):
            replacement = patch.object(smoke.socket, name, value, create=True)
            replacement.start()
            self.addCleanup(replacement.stop)

    def denied(self, family, *args):
        if family in (smoke.socket.AF_UNIX, smoke.socket.AF_VSOCK):
            raise OSError(errno.EAFNOSUPPORT, "fixture denial")
        return Mock()

    def test_both_threads_probe_all_forbidden_creation_variants(self):
        def create(family, *args):
            if family == smoke.socket.AF_INET:
                result = Mock()
                result.__enter__ = Mock(return_value=result)
                result.__exit__ = Mock(return_value=False)
                return result
            return self.denied(family, *args)

        with patch.object(smoke.socket, "socket", side_effect=create) as single, \
                patch.object(smoke.socket, "socketpair", side_effect=self.denied) as pair:
            smoke.probe_inherited_filter()
        self.assertEqual(single.call_count, 10)
        self.assertEqual(pair.call_count, 8)
        for family in (smoke.socket.AF_UNIX, smoke.socket.AF_VSOCK):
            for kind in (smoke.socket.SOCK_STREAM, smoke.socket.SOCK_DGRAM):
                self.assertEqual(pair.call_args_list.count(unittest.mock.call(family, kind)), 2)

    def test_successful_forbidden_creation_closes_descriptor_and_fails(self):
        leaked = Mock()
        with patch.object(smoke.socket, "socket", return_value=leaked):
            with self.assertRaisesRegex(RuntimeError, "forbidden socket"):
                smoke.probe_inherited_filter()
        leaked.close.assert_called_once()

    def test_successful_forbidden_pair_closes_both_descriptors(self):
        left, right = Mock(), Mock()
        with patch.object(smoke.socket, "socket", side_effect=self.denied), \
                patch.object(smoke.socket, "socketpair", return_value=(left, right)):
            with self.assertRaisesRegex(RuntimeError, "forbidden socket"):
                smoke.probe_socket_filter()
        left.close.assert_called_once()
        right.close.assert_called_once()

    def test_wrong_errno_is_rejected(self):
        with patch.object(smoke.socket, "socket", side_effect=OSError(errno.EPERM, "fixture")):
            with self.assertRaisesRegex(RuntimeError, "unexpected socket filter errno"):
                smoke.probe_socket_filter()

    def test_thread_only_bypass_blocks_launch(self):
        installer = threading.get_ident()

        def probe():
            if threading.get_ident() != installer:
                raise RuntimeError("fixture bypass")

        with patch.object(smoke, "probe_socket_filter", side_effect=probe):
            with self.assertRaisesRegex(RuntimeError, "thread inheritance") as error:
                smoke.probe_inherited_filter()
        self.assertEqual(str(error.exception.__cause__), "fixture bypass")

    def test_allowed_ipv4_must_still_succeed(self):
        def create(family, *args):
            if family == smoke.socket.AF_INET:
                raise OSError(errno.EAFNOSUPPORT, "fixture overrestriction")
            return self.denied(family, *args)

        with patch.object(smoke.socket, "socket", side_effect=create), \
                patch.object(smoke.socket, "socketpair", side_effect=self.denied):
            with self.assertRaises(OSError):
                smoke.probe_inherited_filter()

    def test_unjoined_thread_blocks_launch(self):
        with patch.object(smoke, "probe_socket_filter"), \
                patch.object(smoke.threading, "Thread") as thread:
            thread.return_value.is_alive.return_value = True
            with self.assertRaisesRegex(RuntimeError, "thread probe timed out"):
                smoke.probe_inherited_filter()
        thread.return_value.join.assert_called_once_with(timeout=5)

    def test_non_linux_install_fails_before_loading_library(self):
        with patch.object(smoke.sys, "platform", "win32"), \
                patch.object(smoke.ctypes, "CDLL") as library:
            with self.assertRaisesRegex(RuntimeError, "prerequisites missing"):
                smoke.install_and_probe()
        library.assert_not_called()
