"""CI-only native netns regression; no Ollama or model, no network requests.

sudo is used only for the fixed namespace creation and dropping privileges.
The child runs as the original non-root CI user, not as root. The test
must fail if namespace creation or real procfs observation is unavailable.
"""
import os
import select
import shutil
import subprocess
import sys
from contextlib import ExitStack
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from backend import lean_local_network_namespace as network
from tests.test_lean_local_artifact import profile


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    require(sys.platform == "linux" and os.getuid() != 0,
            "native namespace test requires non-root Linux")
    require(network.identity.supported(), "pidfd/procfs unavailable")
    sudo, unshare, setpriv = (shutil.which(name) for name in ("sudo", "unshare", "setpriv"))
    require(all((sudo, unshare, setpriv)), "missing native test prerequisites")
    # Only the fixed utility commands run with elevated privileges; Python
    # runs after setpriv drops uid/gid, supplementary groups and capabilities.
    child_code = (
        "import os,sys; print(os.getpid(), os.getuid(), os.geteuid(), flush=True); "
        "sys.stdin.buffer.read()"
    )
    command = [sudo, "-n", unshare, "--net", "--", setpriv,
               "--reuid", str(os.getuid()), "--regid", str(os.getgid()),
               "--clear-groups", "--bounding-set=-all", "--inh-caps=-all",
               "--ambient-caps=-all", "--no-new-privs",
               sys.executable, "-I", "-c", child_code]
    with ExitStack() as stack:
        host = os.open("/proc/self/ns/net", os.O_RDONLY | os.O_CLOEXEC)
        stack.callback(os.close, host)
        with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=None, text=False) as child:
            try:
                require(bool(select.select([child.stdout], [], [], 10)[0]),
                        "namespace child did not report readiness")
                fields = child.stdout.readline(128).split()
                require(len(fields) == 3 and all(x.isdigit() for x in fields),
                        "invalid readiness message")
                pid, uid, euid = map(int, fields)
                require(pid > 0 and uid == euid == os.getuid() and uid != 0,
                        "namespace child did not drop privileges")
                target = os.open("/proc/" + str(pid) + "/ns/net",
                                 os.O_RDONLY | os.O_CLOEXEC)
                stack.callback(os.close, target)
                raw = profile(b"weights")
                positive = network.observe_network_namespace(
                    raw, pid=pid, host_netns_fd=host, runtime_netns_fd=target)
                require(positive["status"] == "network_namespace_snapshot_observed",
                        "native separate namespace observation failed: " + str(positive["error"]))
                require(positive["network_namespace_identity"] == network._namespace_key(target),
                        "incorrect observed namespace identity")
                require(network._namespace_key(host) != network._namespace_key(target),
                        "namespace is not distinct")
                negative = network.observe_network_namespace(
                    raw, pid=os.getpid(), host_netns_fd=host, runtime_netns_fd=target)
                require(negative["error"] == "namespace_process_mismatch",
                        "host process incorrectly accepted")
                for result in (positive, negative):
                    for flag in ("offline_verified", "available", "execution_allowed",
                                 "model_called", "external_transfer_allowed", "certificate"):
                        require(result[flag] is False, "unexpected authority: " + flag)
            finally:
                child.stdin.close()
                try:
                    child.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait(timeout=5)
                    raise
            require(child.returncode == 0, "native namespace child failed")
    print("ATLAS_NATIVE_NETNS_OBSERVED: separate namespace, host mismatch rejected; offline unverified")


if __name__ == "__main__":
    main()
