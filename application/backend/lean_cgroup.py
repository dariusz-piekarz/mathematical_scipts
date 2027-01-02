"""Opt-in Linux cgroup v2 aggregate-memory protection for local Lean runs.

Requires a delegated writable cgroup v2 subtree with the memory controller
already enabled. For non-root domain cgroups, the application must reside in
an immediate child of the explicitly configured delegated parent.
Never modifies the parent's controller configuration.
"""
from __future__ import annotations

import math
import os
from pathlib import Path
import re
import sys
import tempfile
import time

CGROUP_MOUNT = Path("/sys/fs/cgroup")
MIN_MEMORY_MB = 512
MAX_MEMORY_MB = 65536
CPU_PERIOD_US = 100000
MAX_CPU_EQUIVALENTS = 16
MAX_OBSERVED_PROCESSES = 256
MAX_GROUP_ENTRIES = 512
MAX_GROUP_TASKS = 4096


def _member_pids(raw: bytes) -> tuple[int, ...]:
    """Conservative cgroup.procs subset; repeated/zero/ambiguous IDs block."""
    if not raw.endswith(b"\n") or len(raw) > 4096:
        raise ValueError("invalid group members")
    lines = raw[:-1].split(b"\n")
    if (not 1 <= len(lines) <= MAX_OBSERVED_PROCESSES
            or any(re.fullmatch(rb"[1-9][0-9]{0,9}", line) is None for line in lines)):
        raise ValueError("invalid group members")
    members = tuple(sorted(int(line) for line in lines))
    if members[-1] > 2**31 - 1 or len(set(members)) != len(members):
        raise ValueError("invalid group members")
    return members


class CgroupUnavailable(RuntimeError):
    """Requested aggregate-memory protection cannot be enforced."""


def configured_total_memory_mb() -> int | None:
    raw = os.environ.get("MATLIB_LEAN_TOTAL_MEMORY_MB")
    if raw is None:
        return None
    if not re.fullmatch(r"[1-9][0-9]{0,4}", raw):
        raise ValueError("MATLIB_LEAN_TOTAL_MEMORY_MB musi być liczbą 512–65536 MiB.")
    limit = int(raw)
    if not MIN_MEMORY_MB <= limit <= MAX_MEMORY_MB:
        raise ValueError("MATLIB_LEAN_TOTAL_MEMORY_MB musi być z zakresu 512–65536 MiB.")
    return limit


def _select_parent(root: Path, current: Path, configured: str | None) -> Path:
    """An explicit delegation may be only the current leaf's immediate parent."""
    if not current.is_relative_to(root) or not current.is_dir():
        raise CgroupUnavailable("Ścieżka cgroup wykracza poza punkt montowania.")
    if configured is None:
        return current
    requested = Path(configured)
    if not requested.is_absolute():
        raise CgroupUnavailable("Delegowana cgroup wymaga bezwzględnej ścieżki.")
    parent = requested.resolve()
    if current == root or parent == root or parent != current.parent:
        raise CgroupUnavailable("Delegowana cgroup musi być bezpośrednim rodzicem grupy aplikacji poza korzeniem.")
    return parent


def _delegated_parent() -> Path:
    if not sys.platform.startswith("linux") or not (CGROUP_MOUNT / "cgroup.controllers").is_file():
        raise CgroupUnavailable("Brak hierarchii Linux cgroup v2.")
    try:
        lines = Path("/proc/self/cgroup").read_text(encoding="ascii").splitlines()
        entries = [line[3:] for line in lines if line.startswith("0::")]
        if len(entries) != 1 or not entries[0].startswith("/"):
            raise CgroupUnavailable("Brak jednoznacznej ścieżki własnej cgroup v2.")
        root = CGROUP_MOUNT.resolve()
        current = (root / entries[0].lstrip("/")).resolve()
        parent = _select_parent(root, current, os.environ.get("MATLIB_LEAN_CGROUP_PARENT"))
        if "memory" not in (parent / "cgroup.subtree_control").read_text(encoding="ascii").split():
            raise CgroupUnavailable("Kontroler memory nie jest delegowany do podgrup.")
    except (OSError, UnicodeError) as exc:
        raise CgroupUnavailable("Nie można sprawdzić delegacji Linux cgroup v2.") from exc
    return parent


def available() -> bool:
    try:
        _delegated_parent()
    except CgroupUnavailable:
        return False
    return True  # Actual filesystem permission is checked during creation.


class ProcessGroup:
    def __init__(self, path: Path):
        self.path = path

    @classmethod
    def create(cls, limit_mb: int, *, cpu_equivalents: int | None = None,
               task_limit: int | None = None) -> "ProcessGroup":
        """Optional CPU bandwidth and pids-controller task (including thread) cap."""
        if type(limit_mb) is not int or not MIN_MEMORY_MB <= limit_mb <= MAX_MEMORY_MB:
            raise ValueError("Niepoprawny limit pamięci cgroup.")
        if cpu_equivalents is not None and (type(cpu_equivalents) is not int
                                             or not 1 <= cpu_equivalents <= MAX_CPU_EQUIVALENTS):
            raise ValueError("Niepoprawny limit CPU cgroup.")
        if task_limit is not None and (type(task_limit) is not int or not 1 <= task_limit <= MAX_GROUP_TASKS):
            raise ValueError("Niepoprawny limit zadań cgroup.")
        parent = _delegated_parent()
        if cpu_equivalents is not None:
            try:
                if "cpu" not in (parent / "cgroup.subtree_control").read_text(encoding="ascii").split():
                    raise CgroupUnavailable("Kontroler cpu nie jest delegowany.")
            except (OSError, UnicodeError) as exc:
                raise CgroupUnavailable("Nie można sprawdzić delegacji CPU.") from exc
        if task_limit is not None:
            try:
                if "pids" not in (parent / "cgroup.subtree_control").read_text(encoding="ascii").split():
                    raise CgroupUnavailable("Kontroler pids nie jest delegowany.")
            except (OSError, UnicodeError) as exc:
                raise CgroupUnavailable("Nie można sprawdzić delegacji pids.") from exc
        try:
            path = Path(tempfile.mkdtemp(prefix="matlib-lean-", dir=parent))
        except OSError as exc:
            raise CgroupUnavailable("Nie można utworzyć izolowanej cgroup Lean.") from exc
        group = cls(path)
        try:
            if not (path / "cgroup.kill").exists():
                raise CgroupUnavailable("Jądro nie udostępnia cgroup.kill.")
            (path / "memory.max").write_text(str(limit_mb * 1024 * 1024), encoding="ascii")
            (path / "memory.oom.group").write_text("1", encoding="ascii")
            (path / "memory.swap.max").write_text("0", encoding="ascii")
            controls = [("memory.max", str(limit_mb * 1024 * 1024)),
                        ("memory.oom.group", "1"), ("memory.swap.max", "0")]
            if cpu_equivalents is not None:
                quota = f"{cpu_equivalents * CPU_PERIOD_US} {CPU_PERIOD_US}"
                (path / "cpu.max").write_text(quota, encoding="ascii")
                (path / "cpu.max.burst").write_text("0", encoding="ascii")
                controls.extend((("cpu.max", quota), ("cpu.max.burst", "0")))
            if task_limit is not None:
                (path / "pids.max").write_text(str(task_limit), encoding="ascii")
                controls.append(("pids.max", str(task_limit)))
            for name, expected in controls:
                if (path / name).read_text(encoding="ascii").strip() != expected:
                    raise CgroupUnavailable("Ograniczenia pamięci cgroup nie zostały przyjęte.")
        except (OSError, CgroupUnavailable) as exc:
            try:
                path.rmdir()
            except OSError:
                pass
            raise CgroupUnavailable("Nie można wymusić żądanych limitów cgroup.") from exc
        return group

    def kill_and_remove(self) -> bool:
        """Kill remaining descendants; return whether any tasks survived the main PID."""
        populated: bool | None = None
        try:
            events = dict(line.split(maxsplit=1) for line in
                          (self.path / "cgroup.events").read_text(encoding="ascii").splitlines())
            if events.get("populated") in ("0", "1"):
                populated = events["populated"] == "1"
        except (OSError, ValueError):
            pass
        try:
            (self.path / "cgroup.kill").write_text("1", encoding="ascii")
        except OSError as exc:
            raise CgroupUnavailable("Nie udało się zakończyć procesów cgroup Lean.") from exc
        for _ in range(20):
            try:
                self.path.rmdir()
                if populated is None:
                    raise CgroupUnavailable("Nie można zweryfikować zakończenia procesów cgroup Lean.")
                return populated
            except OSError:
                time.sleep(0.05)
        raise CgroupUnavailable("Nie można usunąć cgroup Lean po zatrzymaniu procesu.")


def observe_process_memory_group(pid: int, group_path: Path, limit_mb: int, *,
                                 outer_deadline: float | None = None,
                                 cpu_equivalents: int | None = None,
                                 task_limit: int | None = None) -> dict:
    """Read-only membership and control snapshots of a dedicated leaf cgroup.

    Trusted supervisor controls the mount, path, writers and group lifetime.
    Optional CPU bandwidth snapshot is not a bound on thread count.
    Optional pids.max caps kernel tasks, including threads; pids.current can
    vary between samples but must remain within the requested cap.
    Members are process IDs, not thread IDs or an ancestry/identity proof.
    Child cgroups are unsupported; they would hide recursive membership.
    Not proof of continuous containment, GPU limits or authorization.
    """
    base = {"status": "blocked", "memory_group_snapshot_observed": False,
            "memory_group_identity": None, "memory_limit_bytes": None,
            "cpu_quota_us": None, "cpu_period_us": None,
            "member_pids": None, "member_count": None,
            "task_limit": None, "task_count": None,
            "limits_enforced": False, "execution_allowed": False}

    def reject(error):
        return {**base, "error": error}

    if type(pid) is not int or not 1 <= pid <= 2**31 - 1:
        return reject("invalid_process_id")
    if type(limit_mb) is not int or not MIN_MEMORY_MB <= limit_mb <= MAX_MEMORY_MB:
        return reject("invalid_memory_limit")
    if cpu_equivalents is not None and (type(cpu_equivalents) is not int
                                         or not 1 <= cpu_equivalents <= MAX_CPU_EQUIVALENTS):
        return reject("invalid_cpu_limit")
    if task_limit is not None and (type(task_limit) is not int or not 1 <= task_limit <= MAX_GROUP_TASKS):
        return reject("invalid_task_limit")
    if outer_deadline is not None:
        try:
            if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except (ValueError, OverflowError):
            return reject("invalid_deadline")
    from backend import lean_local_process_identity as identity
    if not identity.supported():
        return reject("memory_group_platform_unsupported")

    def expired():
        return outer_deadline is not None and time.monotonic() >= outer_deadline

    def read_at(directory, name, maximum):
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=directory)
        with os.fdopen(fd, "rb") as stream:
            raw = stream.read(maximum + 1)
        if len(raw) > maximum:
            raise ValueError("oversized control")
        return raw

    from contextlib import ExitStack
    expected = limit_mb * 1024 * 1024
    try:
        if expired():
            return reject("memory_group_timeout")
        root = CGROUP_MOUNT.resolve(strict=True)
        path = Path(group_path)
        if not path.is_absolute() or path.resolve(strict=True) != path:
            return reject("memory_group_path_invalid")
        relative = path.relative_to(root)
        if not relative.parts or not path.name.startswith("matlib-lean-"):
            return reject("memory_group_path_invalid")
        entry = b"0::/" + os.fsencode(relative.as_posix())
        with ExitStack() as stack:
            pidfd = os.pidfd_open(pid, 0)
            stack.callback(os.close, pidfd)
            group = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC)
            stack.callback(os.close, group)
            process = os.open("/proc/" + str(pid), os.O_RDONLY | os.O_DIRECTORY
                              | os.O_NOFOLLOW | os.O_CLOEXEC)
            stack.callback(os.close, process)
            info = os.fstat(group)
            key = info.st_dev, info.st_ino
            baseline_members = None
            task_count = None
            for _ in range(2):
                if identity._exited(pidfd):
                    return reject("process_exited")
                if expired():
                    return reject("memory_group_timeout")
                if read_at(process, "cgroup", 4096).splitlines() != [entry]:
                    return reject("memory_group_membership_mismatch")
                # cgroup.procs covers this group only. Never mistake it for
                # recursive coverage if a supervisor supplies a non-leaf.
                with os.scandir(group) as entries:
                    for count, item in enumerate(entries, 1):
                        if expired():
                            return reject("memory_group_timeout")
                        if count > MAX_GROUP_ENTRIES:
                            return reject("memory_group_entries_exceeded")
                        if item.is_dir(follow_symlinks=False) or item.is_symlink():
                            return reject("memory_group_not_leaf")
                try:
                    members = _member_pids(read_at(group, "cgroup.procs", 4096))
                except ValueError:
                    return reject("memory_group_members_invalid")
                if pid not in members:
                    return reject("memory_group_membership_mismatch")
                if baseline_members is not None and members != baseline_members:
                    return reject("memory_group_members_changed")
                baseline_members = members
                for name, value in (("memory.max", str(expected).encode("ascii")),
                                    ("memory.swap.max", b"0"), ("memory.oom.group", b"1")):
                    if read_at(group, name, 64).strip() != value:
                        return reject("memory_group_control_mismatch")
                if cpu_equivalents is not None:
                    quota = f"{cpu_equivalents * CPU_PERIOD_US} {CPU_PERIOD_US}".encode("ascii")
                    if (read_at(group, "cpu.max", 64).strip() != quota
                            or read_at(group, "cpu.max.burst", 64).strip() != b"0"):
                        return reject("cpu_group_control_mismatch")
                if task_limit is not None:
                    if read_at(group, "pids.max", 32) != f"{task_limit}\n".encode("ascii"):
                        return reject("task_group_control_mismatch")
                    raw_tasks = read_at(group, "pids.current", 32)
                    if re.fullmatch(rb"[1-9][0-9]{0,3}\n", raw_tasks) is None:
                        return reject("task_group_count_invalid")
                    task_count = int(raw_tasks)
                    if not len(members) <= task_count <= task_limit:
                        return reject("task_group_count_exceeded")
                current = os.stat(path, follow_symlinks=False)
                if (current.st_dev, current.st_ino) != key:
                    return reject("memory_group_identity_changed")
            if identity._exited(pidfd):
                return reject("process_exited")
        if expired():
            return reject("memory_group_timeout")
    except (OSError, ValueError, TypeError, OverflowError):
        return reject("memory_group_snapshot_io_error")
    return {**base, "status": "memory_group_snapshot_observed", "error": None,
            "memory_group_snapshot_observed": True, "memory_group_identity": key,
            "memory_limit_bytes": expected,
            "member_pids": baseline_members, "member_count": len(baseline_members),
            "task_limit": task_limit, "task_count": task_count,
            "cpu_quota_us": None if cpu_equivalents is None else cpu_equivalents * CPU_PERIOD_US,
            "cpu_period_us": None if cpu_equivalents is None else CPU_PERIOD_US}
