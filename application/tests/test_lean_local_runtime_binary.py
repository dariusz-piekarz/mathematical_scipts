"""Synthetic runtime binary integrity cases; no model/runtime execution."""
import hashlib
from contextlib import ExitStack
import os
import stat
import tempfile
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import mock_open, patch

from backend import lean_local_runtime_binary as binary
from tests.test_lean_local_artifact import profile


class ExecIdentityTests(unittest.TestCase):
    # Synthetic procfs snapshot: real/effective/saved/filesystem IDs in order.
    status = (b"Name:\tfixture\nUid:\t1000\t1000\t1000\t1000\n"
              b"Gid:\t1001\t1001\t1001\t1001\nGroups:\t\n"
              b"CapInh:\t0000000000000000\nCapPrm:\t0000000000000000\n"
              b"CapEff:\t0000000000000000\nCapBnd:\t0000000000000000\n"
              b"CapAmb:\t0000000000000000\nNoNewPrivs:\t1\nThreads:\t1\n")

    def test_complete_dropped_identity_is_accepted(self):
        self.assertTrue(binary._exec_identity_safe(self.status, 1000, 1001))

    def test_each_uid_gid_slot_must_match_nonroot_identity(self):
        for key, value in ((b"Uid", b"1000"), (b"Gid", b"1001")):
            old = key + b":\t" + b"\t".join([value] * 4)
            for index in range(4):
                for replacement in (b"0", b"2000"):
                    with self.subTest(key=key, index=index, replacement=replacement):
                        ids = [value] * 4
                        ids[index] = replacement
                        raw = self.status.replace(old, key + b":\t" + b"\t".join(ids))
                        self.assertFalse(binary._exec_identity_safe(raw, 1000, 1001))
        for uid, gid in ((0, 1001), (1000, 0), (2000, 1001), (1000, 2000)):
            self.assertFalse(binary._exec_identity_safe(self.status, uid, gid))

    def test_supplementary_groups_and_malformed_ids_are_rejected(self):
        for groups in (b"0", b"1001", b"1001 2000", b"invalid"):
            with self.subTest(groups=groups):
                self.assertFalse(binary._exec_identity_safe(
                    self.status.replace(b"Groups:\t", b"Groups:\t" + groups), 1000, 1001))
        for ids in (b"1000", b"1000 1000 1000", b"1000 1000 1000 1000 1000",
                    b"1000 1000 -1 1000", b"1000 1000 +1000 1000"):
            with self.subTest(ids=ids):
                raw = self.status.replace(b"1000\t1000\t1000\t1000", ids)
                self.assertFalse(binary._exec_identity_safe(raw, 1000, 1001))

    def test_missing_duplicate_or_unsafe_fields_fail_closed(self):
        lines = self.status.splitlines(keepends=True)
        for line in lines[1:]:
            with self.subTest(line=line):
                self.assertFalse(binary._exec_identity_safe(self.status.replace(line, b""), 1000, 1001))
                self.assertFalse(binary._exec_identity_safe(self.status + line, 1000, 1001))
        for key in (b"CapInh", b"CapPrm", b"CapEff", b"CapBnd", b"CapAmb"):
            raw = self.status.replace(key + b":\t0000000000000000", key + b":\t0000000000000001")
            self.assertFalse(binary._exec_identity_safe(raw, 1000, 1001))
        for before, after in ((b"NoNewPrivs:\t1", b"NoNewPrivs:\t0"),
                              (b"Threads:\t1", b"Threads:\t2")):
            self.assertFalse(binary._exec_identity_safe(self.status.replace(before, after), 1000, 1001))
        self.assertFalse(binary._exec_identity_safe(self.status + b"x" * 65536, 1000, 1001))

    def test_unsafe_saved_identity_blocks_before_namespace_and_exec(self):
        from backend import lean_local_network_namespace as network

        unsafe = self.status.replace(b"1000\t1000\t1000\t1000", b"1000\t1000\t0\t1000")
        with patch.object(binary.sys, "platform", "linux"), \
                patch.object(binary.os, "execve") as execute, \
                patch.object(binary.os, "supports_fd", {execute}), \
                patch.object(binary.os, "getuid", return_value=1000, create=True), \
                patch.object(binary.os, "geteuid", return_value=1000, create=True), \
                patch.object(binary.os, "getgid", return_value=1001, create=True), \
                patch.object(binary.os, "getegid", return_value=1001, create=True), \
                patch("builtins.open", mock_open(read_data=unsafe)), \
                patch.object(network, "observe_network_namespace") as namespace:
            result = binary.exec_pinned_ollama(
                profile(b"weights"), 5, expected_runtime_sha256="0" * 64,
                executable="/opt/atlas/ollama", models="/srv/models",
                private_home="/run/private", host_netns_fd=3, runtime_netns_fd=4,
                memory_group_path="/unused", expected_task_limit=128)
        self.assertEqual(result["error"], "runtime_exec_identity_unsafe")
        self.assertFalse(result["execution_allowed"])
        self.assertFalse(result["certificate"])
        namespace.assert_not_called()
        execute.assert_not_called()


class ExecStoreBindingTests(unittest.TestCase):
    group_result = {'status': 'memory_group_snapshot_observed', 'memory_group_snapshot_observed': True,
                    'memory_group_identity': (1, 2), 'task_limit': 128, 'task_count': 1}

    def run_exec(self, *, store_result=None, changed_binary=False, group_hook=None, **options):
        from backend import lean_cgroup, lean_local_network_namespace, lean_local_store
        info = SimpleNamespace(st_mode=stat.S_IFREG | 0o755, st_dev=1, st_ino=2,
                               st_size=4, st_mtime_ns=1, st_ctime_ns=1)
        store_result = store_result or {
            "status": "store_snapshot_verified", "store_launch_path_observed": True,
            "store_read_only_observed": True}
        with ExitStack() as stack:
            def replace(obj, name, **kwargs):
                return stack.enter_context(patch.object(obj, name, create=True, **kwargs))
            replace(binary.sys, "platform", new="linux")
            execute = replace(binary.os, "execve")
            replace(binary.os, "supports_fd", new={execute})
            for name in ("getuid", "geteuid", "getgid", "getegid"):
                replace(binary.os, name, return_value=1000)
            stack.enter_context(patch("builtins.open", mock_open(read_data=b"fixture")))
            replace(binary, "_exec_identity_safe", return_value=True)
            replace(lean_local_network_namespace, "observe_network_namespace",
                    return_value={"status": "network_namespace_snapshot_observed"})
            replace(lean_cgroup, "observe_process_memory_group",
                    side_effect=group_hook, return_value=self.group_result)
            replace(binary.os, "fstat", side_effect=lambda *a, **k: SimpleNamespace(**vars(info)))
            replace(binary.os, "stat", side_effect=lambda *a, **k: SimpleNamespace(**vars(info)))
            replace(binary.os, "pread", return_value=b"\x7fELF")
            verifier = replace(binary, "verify_runtime_binary",
                               return_value={"status": "runtime_binary_integrity_verified"})
            replace(binary.os, "getcwd", return_value="/run/private")
            replace(binary, "_exec_descriptor_error", return_value=None)
            def check_store(*args, **kwargs):
                if changed_binary:
                    # Preserve inode and size: metadata mutation still must block.
                    info.st_mtime_ns += 1
                return store_result
            checked_store = replace(lean_local_store, "verify_store", side_effect=check_store)
            arguments = dict(model_root_fd=8, expected_manifest_sha256="1" * 64, expected_task_limit=128)
            arguments.update(options)
            result = binary.exec_pinned_ollama(
                profile(b"weights"), 5, expected_runtime_sha256="0" * 64,
                executable="/opt/atlas/ollama", models="/srv/models",
                private_home="/run/private", host_netns_fd=3, runtime_netns_fd=4,
                memory_group_path="/unused", **arguments)
        self.assertFalse(result["execution_allowed"])
        self.assertFalse(result["certificate"])
        return result, execute, checked_store, verifier

    def test_explicit_task_limit_is_required_before_any_binary_or_store_check(self):
        for limit in (None, True, 0, -1, 4097, '128', 1.5):
            with self.subTest(limit=limit):
                result, execute, checked, verifier = self.run_exec(expected_task_limit=limit)
                self.assertEqual(result['error'], 'runtime_exec_task_limit_required')
                execute.assert_not_called()
                checked.assert_not_called()
                verifier.assert_not_called()

    def test_same_task_limit_and_deadline_are_checked_twice(self):
        calls = []
        def hook(*args, **kwargs):
            calls.append(kwargs)
            return self.group_result
        result, execute, _, verifier = self.run_exec(group_hook=hook)
        self.assertEqual(result['error'], 'runtime_exec_unexpected_return')
        execute.assert_called_once()
        self.assertEqual(len(calls), 2)
        self.assertEqual([x['task_limit'] for x in calls], [128, 128])
        self.assertEqual([x['outer_deadline'] for x in calls],
                         [verifier.call_args.kwargs['outer_deadline']] * 2)

    def test_missing_incomplete_or_wrong_task_evidence_prevents_exec(self):
        for field, value in (('task_limit', None), ('task_limit', True), ('task_limit', 129),
                             ('task_count', None), ('task_count', 0), ('task_count', 129),
                             ('memory_group_identity', None), ('memory_group_snapshot_observed', False)):
            with self.subTest(field=field):
                result, execute, checked, verifier = self.run_exec(group_hook=lambda *a, **k: {
                    **self.group_result, field: value})
                self.assertEqual(result['error'], 'runtime_exec_task_limit_unbound')
                execute.assert_not_called()
                checked.assert_not_called()
                verifier.assert_not_called()

    def test_postflight_task_failure_or_group_replacement_prevents_exec(self):
        for change, error in (({'status': 'blocked', 'error': 'task_group_control_mismatch'},
                                'task_group_control_mismatch'),
                               ({'task_limit': 129}, 'runtime_exec_task_limit_unbound'),
                               ({'memory_group_identity': (3, 4)}, 'runtime_exec_group_changed')):
            count = 0
            def hook(*args, **kwargs):
                nonlocal count
                count += 1
                return {**self.group_result, **(change if count == 2 else {})}
            with self.subTest(change=change):
                result, execute, checked, verifier = self.run_exec(group_hook=hook)
                self.assertEqual(result['error'], error)
                self.assertEqual(count, 2)
                checked.assert_called_once()
                verifier.assert_called_once()
                execute.assert_not_called()

    def test_version_smoke_cannot_omit_the_task_limit(self):
        result, execute, _, _ = self.run_exec(model_root_fd=None, expected_manifest_sha256=None,
                                              expected_task_limit=None)
        self.assertEqual(result['error'], 'runtime_exec_task_limit_required')
        execute.assert_not_called()

    def test_exact_environment_store_and_shared_deadline_precede_exec(self):
        result, execute, checked, verifier = self.run_exec()
        self.assertEqual(result["error"], "runtime_exec_unexpected_return")
        execute.assert_called_once()
        self.assertEqual(checked.call_args.kwargs["models_path"],
                         execute.call_args.args[2]["OLLAMA_MODELS"])
        self.assertEqual(checked.call_args.kwargs["root_fd"], 8)
        self.assertIs(checked.call_args.kwargs["require_read_only"], True)
        self.assertEqual(checked.call_args.kwargs["expected_manifest_sha256"], "1" * 64)
        self.assertEqual(checked.call_args.kwargs["outer_deadline"],
                         verifier.call_args.kwargs["outer_deadline"])

    def test_failed_or_unbound_store_never_reaches_exec(self):
        for evidence in ({"status": "blocked", "error": "manifest_invalid"},
                         {"status": "store_snapshot_verified"},
                         {"status": "store_snapshot_verified", "store_launch_path_observed": False}):
            with self.subTest(evidence=evidence):
                result, execute, _, _ = self.run_exec(store_result=evidence)
                self.assertEqual(result["status"], "blocked")
                execute.assert_not_called()

    def test_binary_changed_during_store_verification_blocks_exec(self):
        result, execute, _, _ = self.run_exec(changed_binary=True)
        self.assertEqual(result["error"], "runtime_exec_file_changed")
        execute.assert_not_called()

    def test_partial_or_invalid_store_binding_fails_before_verification(self):
        for options in (dict(model_root_fd=None), dict(expected_manifest_sha256=None),
                        dict(model_root_fd=True), dict(model_root_fd=2)):
            with self.subTest(options=options):
                result, execute, checked, verifier = self.run_exec(**options)
                self.assertEqual(result["status"], "blocked")
                execute.assert_not_called()
                checked.assert_not_called()
                verifier.assert_not_called()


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
                    memory_group_path="/unused", expected_task_limit=128)
                self.assertEqual(result["error"], "runtime_exec_identity_unsafe")
                self.assertFalse(result["execution_allowed"])
