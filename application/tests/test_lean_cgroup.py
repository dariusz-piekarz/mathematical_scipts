"""Fail-closed and lifecycle checks for optional Linux cgroup v2 Lean runs."""
from __future__ import annotations

import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from backend import lean_cgroup, lean_cgroup_exec, lean_process


class LeanCgroupTests(unittest.TestCase):
    def test_member_parser_is_bounded_canonical_and_order_independent(self):
        self.assertEqual(lean_cgroup._member_pids(b"42\n1\n"), (1, 42))
        self.assertEqual(lean_cgroup._member_pids(b"2147483647\n"), (2**31 - 1,))
        maximum = lean_cgroup.MAX_OBSERVED_PROCESSES
        raw = b"".join(str(i).encode('ascii') + b"\n" for i in range(1, maximum + 1))
        self.assertEqual(len(lean_cgroup._member_pids(raw)), maximum)
        for invalid in (b"", b"0\n", b"01\n", b"1\n1\n", b"1\n\n", b"+1\n",
                        b" 1\n", b"1 \n", b"2147483648\n", b"99999999999\n",
                        b"\xff\n", b"1\r\n", b"1\v2\n", b"1", raw + b"999\n"):
            with self.subTest(raw=invalid):
                with self.assertRaises(ValueError):
                    lean_cgroup._member_pids(invalid)

    def _synthetic_group_observation(self, *, changed=None, child=False, maximum=None,
                                     child_after_read=False, task_limit=None, task_max=b'8\n',
                                     task_current=b'2\n'):
        """Real directory descriptors and self pidfd; synthetic cgroup files."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            group = root / 'matlib-lean-members'
            group.mkdir()
            proc = root / 'synthetic-proc'
            proc.mkdir()
            (proc / 'cgroup').write_bytes(b'0::/matlib-lean-members\n')
            files = {'cgroup.procs': str(os.getpid()) + '\n', 'memory.max': str(512 * 1024**2),
                     'memory.swap.max': '0', 'memory.oom.group': '1'}
            for name, value in files.items():
                (group / name).write_bytes(value.encode('ascii'))
            if task_limit is not None:
                (group / 'pids.max').write_bytes(task_max)
                (group / 'pids.current').write_bytes(task_current)
            if child:
                (group / 'nested').mkdir()
            actual_open, actual_parser = os.open, lean_cgroup._member_pids
            from backend import lean_local_process_identity as identity
            # Wrapping os.open must not change capability discovery: the
            # wrapper is absent from os.supports_dir_fd although it forwards it.
            actual_supported = identity.supported()
            def open_at(path, *args, **kwargs):
                if path == '/proc/' + str(os.getpid()):
                    path = proc
                return actual_open(path, *args, **kwargs)
            def parse(raw):
                result = actual_parser(raw)
                if changed is not None:
                    (group / 'cgroup.procs').write_bytes(changed)
                if child_after_read:
                    (group / 'late-child').mkdir(exist_ok=True)
                return result
            with patch.object(lean_cgroup, 'CGROUP_MOUNT', root), \
                 patch.object(identity, 'supported', return_value=actual_supported), \
                 patch.object(os, 'open', side_effect=open_at), \
                 patch.object(lean_cgroup, '_member_pids', side_effect=parse), \
                 patch.object(lean_cgroup, 'MAX_GROUP_ENTRIES',
                              lean_cgroup.MAX_GROUP_ENTRIES if maximum is None else maximum):
                return lean_cgroup.observe_process_memory_group(os.getpid(), group, 512, task_limit=task_limit)

    def test_task_limit_validation_and_delegation_before_creation(self):
        for limit in (True, 0, -1, 4097, '8', 1.5):
            with self.subTest(limit=limit):
                with self.assertRaises(ValueError):
                    lean_cgroup.ProcessGroup.create(512, task_limit=limit)
                result = lean_cgroup.observe_process_memory_group(1, Path('/unused'), 512, task_limit=limit)
                self.assertEqual(result['error'], 'invalid_task_limit')
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            control = parent / 'cgroup.subtree_control'
            control.write_text('memory', encoding='ascii')
            with patch.object(lean_cgroup, '_delegated_parent', return_value=parent), \
                 patch.object(lean_cgroup.tempfile, 'mkdtemp') as create:
                with self.assertRaisesRegex(lean_cgroup.CgroupUnavailable, 'pids'):
                    lean_cgroup.ProcessGroup.create(512, task_limit=8)
                create.assert_not_called()

    def test_task_limit_is_written_and_read_back_before_return(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            (parent / 'cgroup.subtree_control').write_text('memory pids', encoding='ascii')
            group = parent / 'matlib-lean-tasks'
            group.mkdir()
            (group / 'cgroup.kill').write_text('', encoding='ascii')
            actual_read = Path.read_text
            for reject in (False, True):
                def read(path, *args, **kwargs):
                    if reject and path.name == 'pids.max':
                        return 'max\n'
                    return actual_read(path, *args, **kwargs)
                with self.subTest(reject=reject), \
                     patch.object(lean_cgroup, '_delegated_parent', return_value=parent), \
                     patch.object(lean_cgroup.tempfile, 'mkdtemp', return_value=str(group)), \
                     patch.object(Path, 'read_text', read):
                    if reject:
                        with self.assertRaises(lean_cgroup.CgroupUnavailable):
                            lean_cgroup.ProcessGroup.create(512, task_limit=8)
                    else:
                        lean_cgroup.ProcessGroup.create(512, task_limit=8)
                        self.assertEqual((group / 'pids.max').read_text(), '8')

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux cgroup v2 only")
    def test_task_snapshots_are_bounded_and_fail_closed(self):
        result = self._synthetic_group_observation(task_limit=8)
        self.assertEqual(result['status'], 'memory_group_snapshot_observed', result)
        self.assertEqual((result['task_limit'], result['task_count']), (8, 2))
        for options, error in (
                ({'task_max': b'max\n'}, 'task_group_control_mismatch'),
                ({'task_max': b'9\n'}, 'task_group_control_mismatch'),
                ({'task_current': b'0\n'}, 'task_group_count_invalid'),
                ({'task_current': b'09\n'}, 'task_group_count_invalid'),
                ({'task_current': b'9\n'}, 'task_group_count_exceeded'),
                ({'task_current': b'1' * 33}, 'memory_group_snapshot_io_error')):
            with self.subTest(options=options):
                result = self._synthetic_group_observation(task_limit=8, **options)
                self.assertEqual(result['error'], error)
                self.assertIsNone(result['task_limit'])
                self.assertIsNone(result['task_count'])

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux cgroup v2 only")
    def test_member_snapshot_with_real_descriptors_and_synthetic_controls(self):
        result = self._synthetic_group_observation()
        self.assertEqual(result['status'], 'memory_group_snapshot_observed', result)
        self.assertEqual(result['member_pids'], (os.getpid(),))
        self.assertEqual(result['member_count'], 1)
        self.assertFalse(result['limits_enforced'])
        self.assertFalse(result['execution_allowed'])

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux cgroup v2 only")
    def test_changed_invalid_and_hidden_members_are_blocked(self):
        for options, error in (
                ({'changed': f'{os.getpid()}\n{os.getpid()+1}\n'.encode('ascii')},
                 'memory_group_members_changed'),
                ({'changed': b'0\n'}, 'memory_group_members_invalid'),
                ({'child': True}, 'memory_group_not_leaf'),
                ({'child_after_read': True}, 'memory_group_not_leaf'),
                ({'maximum': 1}, 'memory_group_entries_exceeded')):
            with self.subTest(options=options):
                result = self._synthetic_group_observation(**options)
                self.assertEqual(result['error'], error)
                self.assertIsNone(result['member_pids'])
                self.assertIsNone(result['member_count'])
                self.assertFalse(result['execution_allowed'])

    def test_total_limit_configuration_rejects_invalid_values(self):
        for raw in ("0", "256", "65537", "-1", "invalid", " 8192", "1024MB"):
            with self.subTest(value=raw), patch.dict(
                os.environ, {"MATLIB_LEAN_TOTAL_MEMORY_MB": raw}
            ):
                with self.assertRaises(ValueError):
                    lean_cgroup.configured_total_memory_mb()
        with patch.dict(os.environ, {"MATLIB_LEAN_TOTAL_MEMORY_MB": "8192"}):
            self.assertEqual(lean_cgroup.configured_total_memory_mb(), 8192)

    def test_explicit_parent_is_only_immediate_nonroot_parent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            parent = root / "delegated"
            current = parent / "client"
            current.mkdir(parents=True)
            sibling = root / "other"
            sibling.mkdir()
            self.assertEqual(lean_cgroup._select_parent(root, current, None), current)
            self.assertEqual(lean_cgroup._select_parent(root, current, str(parent)), parent)
            for invalid in ("", "delegated", str(root), str(current), str(sibling)):
                with self.subTest(invalid=invalid):
                    with self.assertRaises(lean_cgroup.CgroupUnavailable):
                        lean_cgroup._select_parent(root, current, invalid)
            with self.assertRaises(lean_cgroup.CgroupUnavailable):
                lean_cgroup._select_parent(root, root, str(root))

    def test_missing_populated_event_does_not_claim_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "cgroup.events").write_text("frozen 0\n", encoding="ascii")
            (path / "cgroup.kill").write_text("", encoding="ascii")
            with patch.object(Path, "rmdir", return_value=None):
                with self.assertRaises(lean_cgroup.CgroupUnavailable):
                    lean_cgroup.ProcessGroup(path).kill_and_remove()

    def test_missing_delegation_refuses_request(self):
        with patch("backend.lean_cgroup._delegated_parent",
                   side_effect=lean_cgroup.CgroupUnavailable("not delegated")):
            self.assertFalse(lean_cgroup.available())
            with self.assertRaises(lean_cgroup.CgroupUnavailable):
                lean_cgroup.ProcessGroup.create(1024)

    def test_missing_kernel_cgroup_kill_is_rejected_and_directory_cleaned(self):
        with tempfile.TemporaryDirectory() as tmp, \
             patch("backend.lean_cgroup._delegated_parent", return_value=Path(tmp)):
            with self.assertRaises(lean_cgroup.CgroupUnavailable):
                lean_cgroup.ProcessGroup.create(512)
            self.assertFalse(list(Path(tmp).iterdir()))

    def test_cgroup_configures_memory_swap_and_oom_then_kills_survivors(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            directory = parent / "matlib-lean-simulated"
            directory.mkdir()
            for name in ("cgroup.kill", "memory.max", "memory.swap.max",
                         "memory.oom.group", "cgroup.events"):
                (directory / name).write_text("", encoding="ascii")
            with patch("backend.lean_cgroup._delegated_parent", return_value=parent), \
                 patch("backend.lean_cgroup.tempfile.mkdtemp",
                       return_value=str(directory)):
                group = lean_cgroup.ProcessGroup.create(1024)
            self.assertEqual((directory / "memory.max").read_text(), str(1024 * 1024 * 1024))
            self.assertEqual((directory / "memory.swap.max").read_text(), "0")
            self.assertEqual((directory / "memory.oom.group").read_text(), "1")
            (directory / "cgroup.events").write_text("populated 1\n", encoding="ascii")
            # Real cgroup control files are virtual: rmdir removes the directory
            # even though they appear in a listing. Simulate that kernel behavior.
            with patch.object(Path, "rmdir", return_value=None) as remove:
                self.assertTrue(group.kill_and_remove())
                remove.assert_called_once()
            self.assertEqual((directory / "cgroup.kill").read_text(), "1")

    def test_optional_cpu_quota_configuration(self):
        for invalid in (True, 0, 17, 1.5):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    lean_cgroup.ProcessGroup.create(512, cpu_equivalents=invalid)
                self.assertEqual(lean_cgroup.observe_process_memory_group(
                    1, Path("/unused"), 512, cpu_equivalents=invalid)["error"],
                    "invalid_cpu_limit")
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            (parent / "cgroup.subtree_control").write_text("memory", encoding="ascii")
            with patch.object(lean_cgroup, "_delegated_parent", return_value=parent):
                with self.assertRaises(lean_cgroup.CgroupUnavailable):
                    lean_cgroup.ProcessGroup.create(512, cpu_equivalents=1)
                self.assertEqual(len(list(parent.iterdir())), 1)
                (parent / "cgroup.subtree_control").write_text("memory cpu", encoding="ascii")
                directory = parent / "matlib-lean-cpu"
                directory.mkdir()
                for name in ("cgroup.kill", "memory.max", "memory.swap.max",
                             "memory.oom.group", "cpu.max", "cpu.max.burst"):
                    (directory / name).write_text("", encoding="ascii")
                with patch.object(lean_cgroup.tempfile, "mkdtemp", return_value=str(directory)):
                    lean_cgroup.ProcessGroup.create(512, cpu_equivalents=2)
                self.assertEqual((directory / "cpu.max").read_text(), "200000 100000")
                self.assertEqual((directory / "cpu.max.burst").read_text(), "0")

    @patch("backend.lean_process.lean_windows_job.available", return_value=False)
    def test_runner_does_not_spawn_without_delegated_group(self, _windows_job):
        with patch("backend.lean_cgroup.ProcessGroup.create",
                   side_effect=lean_cgroup.CgroupUnavailable("not writable")), \
             patch("backend.lean_process._execute_process") as spawn:
            with self.assertRaises(lean_cgroup.CgroupUnavailable):
                lean_process.execute_registered(
                    [sys.executable, "-c", "print('not run')"], Path.cwd(),
                    timeout=3, total_memory_mb=512)
            spawn.assert_not_called()

    def test_child_is_attached_before_exec(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = ["lean_cgroup_exec.py", tmp, "--", "tool", "--version"]
            with patch.object(sys, "argv", args), \
                 patch("backend.lean_cgroup_exec.os.execvp",
                       side_effect=RuntimeError("exec reached")) as execute:
                with self.assertRaisesRegex(RuntimeError, "exec reached"):
                    lean_cgroup_exec.main()
            self.assertEqual((Path(tmp) / "cgroup.procs").read_text(), str(os.getpid()))
            execute.assert_called_once_with("tool", ["tool", "--version"])

    def test_failed_attach_never_executes_toolchain(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = ["lean_cgroup_exec.py", str(Path(tmp) / "missing"), "--", "tool"]
            with patch.object(sys, "argv", args), \
                 patch("backend.lean_cgroup_exec.os.execvp") as execute:
                self.assertEqual(lean_cgroup_exec.main(), 125)
                execute.assert_not_called()

    @patch("backend.lean_process.lean_windows_job.available", return_value=False)
    def test_successful_group_cleanup_and_surviving_process_refusal(self, _windows_job):
        group = MagicMock()
        group.path = Path("/synthetic/test-group")
        group.kill_and_remove.return_value = False
        with patch("backend.lean_cgroup.ProcessGroup.create", return_value=group), \
             patch("backend.lean_process._execute_process",
                   return_value=(0, "ok", False)) as execute:
            result = lean_process.execute_registered(
                ["lake", "env", "lean", "src/Test.lean"], Path.cwd(),
                timeout=10, total_memory_mb=1024)
        self.assertEqual(result, (0, "ok", False))
        self.assertTrue(execute.call_args.args[0][1].endswith("lean_cgroup_exec.py"))
        self.assertEqual(execute.call_args.args[0][-4:],
                         ["lake", "env", "lean", "src/Test.lean"])
        group.kill_and_remove.assert_called_once()

        group.kill_and_remove.reset_mock()
        group.kill_and_remove.return_value = True
        with patch("backend.lean_cgroup.ProcessGroup.create", return_value=group), \
             patch("backend.lean_process._execute_process",
                   return_value=(0, "ok", False)):
            with self.assertRaises(lean_cgroup.CgroupUnavailable):
                lean_process.execute_registered(
                    ["lake"], Path.cwd(), timeout=10, total_memory_mb=1024)
        group.kill_and_remove.assert_called_once()

    @patch("backend.lean_process.lean_windows_job.available", return_value=False)
    def test_group_cleaned_even_when_spawn_fails(self, _windows_job):
        group = MagicMock()
        group.path = Path("/synthetic/test-group")
        group.kill_and_remove.return_value = False
        with patch("backend.lean_cgroup.ProcessGroup.create", return_value=group), \
             patch("backend.lean_process._execute_process",
                   side_effect=OSError("missing executable")):
            with self.assertRaises(OSError):
                lean_process.execute_registered(
                    ["lake"], Path.cwd(), timeout=10, total_memory_mb=1024)
        group.kill_and_remove.assert_called_once()

    def test_memory_group_observer_rejects_bad_inputs(self):
        for pid, limit, error in ((True, 512, "invalid_process_id"),
                                  (1, 0, "invalid_memory_limit")):
            result = lean_cgroup.observe_process_memory_group(pid, Path("/unused"), limit)
            self.assertEqual(result["error"], error)
            self.assertFalse(result["limits_enforced"])
            self.assertFalse(result["execution_allowed"])
        result = lean_cgroup.observe_process_memory_group(1, Path("/unused"), 512,
                                                          outer_deadline=float("nan"))
        self.assertEqual(result["error"], "invalid_deadline")

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux cgroup v2 only")
    def test_native_task_limit_when_delegated(self):
        import subprocess
        import select
        import time

        if not lean_cgroup.available():
            self.skipTest("No delegated memory controller on this host")
        try:
            group = lean_cgroup.ProcessGroup.create(512, task_limit=2)
        except lean_cgroup.CgroupUnavailable:
            self.skipTest("No delegated pids controller or task limit unavailable")
        code = """
import errno, os, sys, threading
stop = threading.Event()
running = threading.Thread(target=stop.wait)
running.start()
try:
    try:
        pid = os.fork()
    except OSError as exc:
        assert exc.errno == errno.EAGAIN, exc
    else:
        if pid == 0:
            os._exit(0)
        os.waitpid(pid, 0)
        raise AssertionError('fork exceeded pids.max')
    extra = threading.Thread(target=lambda: None)
    try:
        extra.start()
    except RuntimeError:
        pass
    else:
        extra.join()
        raise AssertionError('thread exceeded pids.max')
    print('ready', flush=True)
    sys.stdin.buffer.read()
finally:
    stop.set()
    running.join(timeout=3)
    assert not running.is_alive()
"""
        try:
            command = [sys.executable, str(Path(lean_cgroup_exec.__file__)), str(group.path),
                       '--', sys.executable, '-I', '-c', code]
            with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE) as child:
                try:
                    self.assertTrue(select.select([child.stdout], [], [], 5)[0])
                    self.assertEqual(child.stdout.readline(), b'ready\n')
                    result = lean_cgroup.observe_process_memory_group(
                        child.pid, group.path, 512, task_limit=2,
                        outer_deadline=time.monotonic() + 3)
                    self.assertEqual(result['status'], 'memory_group_snapshot_observed', result)
                    self.assertEqual((result['task_limit'], result['task_count']), (2, 2))
                    self.assertEqual(result['member_pids'], (child.pid,))
                    events = dict(line.split() for line in (group.path / 'pids.events').read_text().splitlines())
                    self.assertGreaterEqual(int(events['max']), 2)
                    self.assertFalse(result['limits_enforced'])
                    self.assertFalse(result['execution_allowed'])
                    negative = lean_cgroup.observe_process_memory_group(child.pid, group.path, 512, task_limit=3)
                    self.assertEqual(negative['error'], 'task_group_control_mismatch')
                finally:
                    child.stdin.close()
                    try:
                        child.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        child.kill()
                        child.wait(timeout=5)
                        raise
            self.assertEqual(child.returncode, 0)
        finally:
            self.assertFalse(group.kill_and_remove())

    def test_task_limit_skip_classification_is_exact(self):
        from scripts.atlas_ci_report import classify_skip
        name = 'tests.test_lean_cgroup.LeanCgroupTests.test_native_task_limit_when_delegated'
        reason = 'No delegated pids controller or task limit unavailable'
        self.assertEqual(classify_skip(name, reason), 'host_cgroup')
        self.assertEqual(classify_skip(name, reason + ' changed'), 'unreviewed')
        self.assertEqual(classify_skip(name.replace('test_native_task_limit', 'test_other_limit'), reason), 'unreviewed')

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux cgroup v2 only")
    def test_native_cpu_quota_when_delegated(self):
        import subprocess
        import time

        if not lean_cgroup.available():
            self.skipTest("No delegated memory controller on this host")
        try:
            group = lean_cgroup.ProcessGroup.create(512, cpu_equivalents=1)
        except lean_cgroup.CgroupUnavailable:
            self.skipTest("No delegated CPU controller or quota unavailable")
        try:
            command = [sys.executable, str(Path(lean_cgroup_exec.__file__)), str(group.path),
                       "--", sys.executable, "-c",
                       "import sys; print('ready', flush=True); sys.stdin.buffer.read()"]
            with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE) as child:
                try:
                    import select
                    self.assertTrue(select.select([child.stdout], [], [], 5)[0])
                    self.assertEqual(child.stdout.readline(), b"ready\n")
                    result = lean_cgroup.observe_process_memory_group(
                        child.pid, group.path, 512, cpu_equivalents=1,
                        outer_deadline=time.monotonic() + 3)
                    self.assertEqual(result["status"], "memory_group_snapshot_observed", result)
                    self.assertEqual((result["cpu_quota_us"], result["cpu_period_us"]),
                                     (100000, 100000))
                    self.assertEqual(result['member_pids'], (child.pid,))
                    self.assertEqual(result['member_count'], 1)
                    self.assertFalse(result["limits_enforced"])
                    negative = lean_cgroup.observe_process_memory_group(
                        child.pid, group.path, 512, cpu_equivalents=2)
                    self.assertEqual(negative["error"], "cpu_group_control_mismatch")
                finally:
                    child.stdin.close()
                    try:
                        child.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        child.kill()
                        child.wait(timeout=5)
                        raise
            self.assertEqual(child.returncode, 0)
        finally:
            self.assertFalse(group.kill_and_remove())

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux cgroup v2 only")
    def test_real_cgroup_is_used_when_delegated(self):
        if not lean_cgroup.available():
            self.skipTest("No delegated memory controller on this host")
        try:
            probe = lean_cgroup.ProcessGroup.create(512)
        except lean_cgroup.CgroupUnavailable:
            self.skipTest("No write access to delegated cgroup v2")
        probe.kill_and_remove()
        code = (
            "import pathlib;"
            "group=next(line[3:] for line in "
            "pathlib.Path('/proc/self/cgroup').read_text().splitlines() "
            "if line.startswith('0::'));"
            "print((pathlib.Path('/sys/fs/cgroup')/group.lstrip('/')/"
            "'memory.max').read_text().strip());"
            "from backend import lean_cgroup;"
            "import os,time;"
            "path=pathlib.Path('/sys/fs/cgroup')/group.lstrip('/');"
            "result=lean_cgroup.observe_process_memory_group(os.getpid(),path,512,"
            "outer_deadline=time.monotonic()+3);"
            "assert result['status']=='memory_group_snapshot_observed',result;"
            "assert result['memory_limit_bytes']==512*1024*1024,result;"
            "assert not result['limits_enforced'] and not result['execution_allowed'],result;"
            "negative=lean_cgroup.observe_process_memory_group(os.getpid(),path,1024);"
            "assert negative['error']=='memory_group_control_mismatch',negative;"
            "print('ATLAS_NATIVE_CGROUP_MEMORY_SNAPSHOT')"
        )
        status, log, timed_out = lean_process.execute_registered(
            [sys.executable, "-c", code], Path.cwd(),
            timeout=10, total_memory_mb=512)
        self.assertEqual(status, 0, log)
        self.assertFalse(timed_out)
        self.assertEqual(log.strip().splitlines(),
                         [str(512 * 1024 * 1024), "ATLAS_NATIVE_CGROUP_MEMORY_SNAPSHOT"])


if __name__ == "__main__":
    unittest.main()
