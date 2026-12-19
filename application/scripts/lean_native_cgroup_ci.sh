#!/usr/bin/env bash
# CI-only bootstrap in a transient, delegated service. Never reconfigure the host root.
set -euo pipefail
test "$(id -u)" -ne 0
relative="$(awk -F: '$1=="0" && $2=="" {print $3}' /proc/self/cgroup)"
case "$relative" in
  /system.slice/atlas-lean-cgroup-*.service) ;;
  *) echo "Refusing unexpected cgroup: $relative" >&2; exit 1 ;;
esac
parent="/sys/fs/cgroup$relative"
grep -qw memory "$parent/cgroup.controllers"
grep -qw cpu "$parent/cgroup.controllers"
grep -qw pids "$parent/cgroup.controllers"
mkdir "$parent/client"
echo "$$" > "$parent/client/cgroup.procs"
echo '+memory +cpu +pids' > "$parent/cgroup.subtree_control"
export MATLIB_LEAN_CGROUP_PARENT="$parent"
"$1" -c 'import sys, unittest
suite = unittest.defaultTestLoader.loadTestsFromNames(["tests.test_lean_cgroup.LeanCgroupTests.test_real_cgroup_is_used_when_delegated", "tests.test_lean_cgroup.LeanCgroupTests.test_native_cpu_quota_when_delegated", "tests.test_lean_cgroup.LeanCgroupTests.test_native_task_limit_when_delegated", "tests.test_lean_local_supervisor.NativeCgroupSupervisorTests.test_runtime_group_is_removed_after_success_and_deadline"])
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() and result.testsRun == 4 and not result.skipped else 1)'

# Exercise integrated network and memory snapshots under the same delegation.
if [ "$#" -eq 1 ]; then
  "$1" scripts/lean_native_netns_ci.py --memory-group
  exec "$1" scripts/lean_native_netns_ci.py --supervised
fi
if [ "$#" -eq 5 ] && [ "$2" = "--ollama-smoke" ]; then
  # The synthetic and real listeners run in separate network namespaces.
  "$1" scripts/lean_native_netns_ci.py --memory-group
  exec "$1" scripts/lean_native_netns_ci.py "$2" "$3" "$4" "$5"
fi
echo "Invalid native fixture arguments" >&2
exit 2
