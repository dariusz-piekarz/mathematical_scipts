"""Named unittest outcomes for the Atlas immutable-revision CI gate.

This reports *actual* skips; a skip is never silently converted to success.
The classifying allowlist is intentionally narrow and matched to test IDs
and exact skip reasons from the existing platform contracts.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import unittest

# Suite-specific skips have to be covered by the separate native/pinned jobs.
# Unknown test IDs or reasons are deliberately classified as 'unreviewed'.
EXPECTED_SKIPS = (
    ("tests.test_lean_local_launcher.NativePreparedLauncherTests.", "Linux prepared launcher requires fork, pidfd and no-follow", "posix_native"),
    ("tests.test_lean_local_supervisor.", "Linux supervisor requires fork, pidfd and no-follow", "posix_native"),
    ("tests.test_lean_local_supervisor.NativeCgroupSupervisorTests.", "No delegated memory controller on this host", "host_cgroup"),
    ("tests.test_lean_local_supervisor.NativeCgroupSupervisorTests.", "No delegated pids controller or task limit unavailable", "host_cgroup"),
    ("tests.test_lean_cgroup.LeanCgroupTests.test_native_task_limit_when_delegated", "No delegated pids controller or task limit unavailable", "host_cgroup"),
    ("tests.test_lean_local_runtime_maps.NativeRuntimeMapsTests.", "Linux executable maps require pidfd and no-follow", "posix_native"),
    ("tests.test_lean_local_inference_observer.NativeInferenceObserverTests.", "Linux inference observer requires pidfd and no-follow", "posix_native"),
    # Native Linux report descriptors, pipes, process groups and metrics stay
    # exercised by index-and-test on Linux; Windows does not emulate isolation.
    ("tests.test_lean_draft_transport.DraftTransportProcessTests.", "Real selector/pipe subprocess regression requires Linux", "posix_native"),
    ("tests.test_lean_draft_transport.", "Linux CI report file safety", "posix_native"),
    ("tests.test_lean_draft_transport.", "Linux subprocess", "posix_native"),
    ("tests.test_lean_rootless_compiler_probe.", "Linux CI report file safety", "posix_native"),
    ("tests.test_lean_rootless_compiler_probe.", "Linux subprocess", "posix_native"),
    ("tests.test_lean_local_store.", "requires Linux dir_fd and no-follow support", "posix_native"),
    ("tests.test_lean_local_runtime_binary.", "Linux procfs only", "posix_native"),
    ("tests.test_lean_process.", "POSIX process group behavior", "posix_native"),
    ("tests.test_lean_process.", "Linux RLIMIT_AS only", "posix_native"),
    ("tests.test_process_resources_benchmark.", "Linux resource metrics", "posix_native"),
    # Exact host limitations, recorded as omissions rather than passed checks.
    ("tests.test_lean_environment.", "Symbolic links are unavailable", "host_symlink_permission"),
    ("tests.test_lean_fingerprint_benchmark.", "Symbolic links are not available", "host_symlink_permission"),
    ("tests.test_lean_olean_cpu_profile.", "Symlinks unavailable", "host_symlink_permission"),
    ("tests.test_lean_paths_benchmark.", "Symlinks unavailable", "host_symlink_permission"),
    ("tests.test_lean_results.", "Symlinks not available on this host", "host_symlink_permission"),
    ("tests.test_lean_results.", "Symlink unavailable for atomic-open race", "host_symlink_permission"),
    ("tests.test_lean_results.", "Symbolic links unavailable on this system", "host_symlink_permission"),
    ("tests.test_lean_results.", "Host does not support POSIX nonblocking FIFOs", "posix_native"),
    ("tests.test_lean_results.", "Windows cannot rename an open result file", "windows_file_sharing"),
    ("tests.test_lean_offline_fixture.", "Linux offline dependency staging", "posix_native"),
    ("tests.test_lean_artifact_manifest.", "Native Windows junction regression", "windows_native"),
    ("tests.test_lean_artifact_manifest.", "Case-sensitive filesystem test; portable paths tested separately", "posix_native"),
    ("tests.test_lean_artifact_manifest.", "Native junction regression covers Windows reparse paths", "posix_native"),
    ("tests.test_lean_windows_job.", "Native Windows Job Objects test", "windows_native"),
    ("tests.test_lean_run_lock.", "Native Windows file-sharing contract", "windows_native"),
    ("tests.test_lean_run_lock.", "Native Windows junction test", "windows_native"),
    ("tests.test_lean_run_lock.", "Windows cannot rename an open CRT lock file", "posix_native"),
    ("tests.test_lean_run_lock.", "Requires POSIX directory symlinks", "posix_native"),
    ("tests.test_lean_run_lock.", "POSIX O_NOFOLLOW requirement", "posix_native"),
    ("tests.test_lean_introspection_real.", "Lake/Mathlib unavailable; no real Lean execution", "pinned_lean"),
    ("tests.test_lean_introspection_core_real.", "Lean unavailable; no compiler execution", "pinned_lean"),
    ("tests.test_lean_cgroup.", "No delegated memory controller on this host", "host_cgroup"),
    ("tests.test_lean_cgroup.", "No write access to delegated cgroup v2", "host_cgroup"),
    ("tests.test_lean_cgroup.", "Linux cgroup v2 only", "linux_cgroup"),
    ("tests.test_local_theorem_compilation.", "pdflatex unavailable", "tex_host"),
)


def classify_skip(test_id: str, reason: str) -> str:
    # Discovery without -t returns 'test_module.Class.test'; explicit module
    # imports instead return 'tests.test_module.Class.test'. Both must match.
    normalized = test_id.removeprefix("tests.")
    for prefix, expected_reason, category in EXPECTED_SKIPS:
        if normalized.startswith(prefix.removeprefix("tests.")) and reason == expected_reason:
            return category
    return "unreviewed"


class NamedResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.outcomes: list[dict[str, str]] = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.outcomes.append({"id": test.id(), "status": "passed"})

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.outcomes.append({
            "id": test.id(), "status": "skipped", "reason": reason,
            "classification": classify_skip(test.id(), reason),
        })

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.outcomes.append({"id": test.id(), "status": "failed"})

    def addError(self, test, err):
        super().addError(test, err)
        self.outcomes.append({"id": test.id(), "status": "error"})

    def addExpectedFailure(self, test, err):
        super().addExpectedFailure(test, err)
        self.outcomes.append({"id": test.id(), "status": "expected_failure"})

    def addUnexpectedSuccess(self, test):
        super().addUnexpectedSuccess(test)
        self.outcomes.append({"id": test.id(), "status": "unexpected_success"})


def report(result: NamedResult, candidate_sha: str, *, pass_id: str) -> dict:
    skips = [x for x in result.outcomes if x["status"] == "skipped"]
    unreviewed = [x for x in skips if x["classification"] == "unreviewed"]
    return {
        "schema": 1,
        "candidate_sha": candidate_sha.lower(),
        "validation_pass": pass_id,
        "runner": sys.platform,
        "executed": result.testsRun,
        "outcome_count": len(result.outcomes),
        "failures": len(result.failures),
        "errors": len(result.errors),
        "unexpected_successes": len(result.unexpectedSuccesses),
        "skipped": len(skips),
        "unreviewed_skips": len(unreviewed),
        "outcomes": result.outcomes,
        "success": bool(result.wasSuccessful() and not unreviewed),
        "certificate": False,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--candidate-sha", required=True)
    parser.add_argument("--pass-id", default="push")
    parser.add_argument("--start", default="tests")
    args = parser.parse_args(argv)
    import re
    if not re.fullmatch(r"[0-9a-fA-F]{40}", args.candidate_sha):
        parser.error("candidate SHA must be a full 40-character Git commit ID")
    suite = unittest.defaultTestLoader.discover(args.start)
    result = unittest.TextTestRunner(verbosity=2, resultclass=NamedResult).run(suite)
    evidence = report(result, args.candidate_sha, pass_id=args.pass_id)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {
        key: evidence[key] for key in ("candidate_sha", "validation_pass", "executed",
                                      "skipped", "unreviewed_skips", "success", "certificate")
    }
    print("ATLAS_UNITTEST_REPORT " + json.dumps(summary, sort_keys=True))
    for item in evidence["outcomes"]:
        if item["status"] == "skipped":
            print("ATLAS_SKIPPED " + json.dumps(item, ensure_ascii=False, sort_keys=True))
    return 0 if evidence["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
