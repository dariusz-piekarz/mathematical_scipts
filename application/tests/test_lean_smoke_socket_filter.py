"""Probe regressions with synthetic syscalls; real seccomp runs in Linux smoke."""
import errno
import hashlib
import io
import os
import subprocess
import tempfile
import threading
import time
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from scripts import lean_smoke_socket_filter as smoke


class SocketFilterProbeTests(unittest.TestCase):
    def test_dependency_hashes_block_modified_unknown_and_late_files(self):
        from scripts import lean_native_netns_ci as native
        from tests.test_lean_local_artifact import profile
        with tempfile.NamedTemporaryFile(delete=False) as file:
            name = file.name
            file.write(b"original library")
        self.addCleanup(os.unlink, name)
        inode = os.stat(name).st_ino
        maps = f"1000-2000 r-xp 0 01:02 {inode} /usr/lib/fixture.so\n".encode()
        open_real = open
        def opened(path, mode):
            if path == "/proc/123/maps":
                return io.BytesIO(maps)
            self.assertEqual(path, "/proc/123/root/usr/lib/fixture.so")
            return open_real(name, "rb")
        pins = {"/usr/lib/fixture.so": hashlib.sha256(b"original library").hexdigest()}
        with patch("builtins.open", side_effect=opened), \
                patch.object(native.os, "major", return_value=1, create=True), \
                patch.object(native.os, "minor", return_value=2, create=True), \
                patch.object(native.os, "ST_RDONLY", 1, create=True), \
                patch.object(native.os, "fstatvfs", return_value=SimpleNamespace(f_flag=1), create=True):
            self.assertEqual(native.check_smoke_executable_maps(
                123, time.monotonic()+5, pins, profile(b"weights")), 1)
            with self.assertRaisesRegex(RuntimeError, "unlisted"):
                native.check_smoke_executable_maps(123, time.monotonic()+5, {}, profile(b"weights"))
            with self.assertRaisesRegex(RuntimeError, "timeout"):
                native.check_smoke_executable_maps(123, time.monotonic()-1, pins, profile(b"weights"))
            with open_real(name, "wb") as writer:
                writer.write(b"tampered library")
            with self.assertRaisesRegex(RuntimeError, "integrity failed"):
                native.check_smoke_executable_maps(123, time.monotonic()+5, pins, profile(b"weights"))

    def test_executable_mapping_inventory_requires_ro_file_backing(self):
        from scripts.lean_native_netns_ci import executable_map_files
        raw = (b"1000-2000 r-xp 0 08:02 123 /usr/lib/libfixture.so\n"
               b"2000-3000 rw-p 0 00:00 0\n"
               b"3000-4000 r-xp 0 00:00 0 [vdso]\n")
        self.assertEqual(executable_map_files(raw), {"/usr/lib/libfixture.so": (8, 2, 123)})
        for bad in (raw.replace(b"r-xp", b"rwxp", 1),
                    raw.replace(b"/usr/lib/libfixture.so", b"/usr/lib/libfixture.so (deleted)"),
                    b"1000-2000 r-xp 0 00:00 0\n", b"malformed", b"x" * (1024*1024+1),
                    raw + b"1000-2000 r-xp 0 08:02 124 /usr/lib/libfixture.so\n"):
            with self.subTest(bad=bad[:80]), self.assertRaises((RuntimeError, ValueError)):
                executable_map_files(bad)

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

    def test_exec_probe_uses_fixed_isolated_interpreter_without_reinstalling_filter(self):
        with patch.object(smoke.subprocess, "run") as run:
            smoke.probe_exec_filter()
        args, kwargs = run.call_args
        command, = args
        self.assertEqual(command[:3], [smoke.sys.executable, "-I", "-c"])
        self.assertIn("probe_inherited_filter()", command[3])
        self.assertNotIn("install_and_probe", command[3])
        self.assertEqual(command[4], str(smoke.Path(smoke.__file__).resolve().parents[1]))
        self.assertEqual(kwargs, dict(
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL, close_fds=True, timeout=10, check=True,
        ))

    def test_exec_probe_failure_blocks_launch(self):
        for error in (OSError("fixture exec failure"),
                      subprocess.CalledProcessError(1, ["fixture"]),
                      subprocess.TimeoutExpired(["fixture"], 10)):
            with self.subTest(error=type(error).__name__), \
                    patch.object(smoke.subprocess, "run", side_effect=error):
                with self.assertRaisesRegex(RuntimeError, "exec inheritance") as raised:
                    smoke.probe_exec_filter()
                self.assertIs(raised.exception.__cause__, error)

    def test_install_requires_thread_and_exec_probes_in_order(self):
        library = Mock()
        library.seccomp_init.return_value = 1
        library.seccomp_syscall_resolve_name.return_value = 1
        library.seccomp_rule_add_array.return_value = 0
        library.seccomp_load.return_value = 0
        calls = Mock()
        with patch.object(smoke.sys, "platform", "linux"), \
                patch.object(smoke.ctypes, "CDLL", return_value=library), \
                patch.object(smoke, "probe_inherited_filter", calls.thread_probe), \
                patch.object(smoke, "probe_exec_filter", calls.exec_probe):
            smoke.install_and_probe()
        self.assertEqual(calls.mock_calls, [unittest.mock.call.thread_probe(),
                                          unittest.mock.call.exec_probe()])
        library.seccomp_release.assert_called_once_with(1)

    def test_failed_installer_probe_prevents_exec_probe(self):
        library = Mock()
        library.seccomp_init.return_value = 1
        library.seccomp_syscall_resolve_name.return_value = 1
        library.seccomp_rule_add_array.return_value = 0
        library.seccomp_load.return_value = 0
        with patch.object(smoke.sys, "platform", "linux"), \
                patch.object(smoke.ctypes, "CDLL", return_value=library), \
                patch.object(smoke, "probe_inherited_filter", side_effect=RuntimeError("fixture")), \
                patch.object(smoke, "probe_exec_filter") as execute:
            with self.assertRaisesRegex(RuntimeError, "fixture"):
                smoke.install_and_probe()
        execute.assert_not_called()
