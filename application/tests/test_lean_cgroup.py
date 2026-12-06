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
