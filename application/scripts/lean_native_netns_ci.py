"""CI-only native netns regression; no Ollama, model or external network requests.

sudo is used only for the fixed namespace creation and dropping privileges.
The child runs as the original non-root CI user, not as root. The test
must fail if namespace creation or real procfs observation is unavailable.
"""
import errno
import hashlib
import json
import os
import select
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
from collections import deque
from contextlib import ExitStack
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from backend import lean_cgroup
from backend import lean_local_network_namespace as network
from tests.test_lean_local_artifact import profile


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def check_process_snapshot(pid, target):
    """Check actual procfs evidence, not merely the arguments to setpriv."""
    directory = Path("/proc") / str(pid)
    with (directory / "status").open("rb") as stream:
        raw = stream.read(65537)
    require(len(raw) <= 65536, "oversized process status")
    wanted = {b"Uid", b"Gid", b"Groups", b"CapInh", b"CapPrm", b"CapEff",
              b"CapBnd", b"CapAmb", b"NoNewPrivs"}
    fields = {}
    for line in raw.splitlines():
        name, sep, value = line.partition(b":")
        if sep and name in wanted:
            require(name not in fields, "duplicate process status field")
            fields[name] = value.split()
    require(set(fields) == wanted, "missing process status field")
    for key, number in ((b"Uid", os.getuid()), (b"Gid", os.getgid())):
        require(fields[key] == [str(number).encode("ascii")] * 4,
                "unexpected real/effective/saved/filesystem identity")
    require(fields[b"Groups"] == [], "supplementary groups present")
    for key in (b"CapInh", b"CapPrm", b"CapEff", b"CapBnd", b"CapAmb"):
        require(fields[key] == [b"0000000000000000"], "nonzero capabilities")
    require(fields[b"NoNewPrivs"] == [b"1"], "no-new-privs not active")
    with (directory / "net/dev").open("rb") as stream:
        table = stream.read(65537)
    require(len(table) <= 65536, "oversized interface table")
    rows = table.splitlines()
    require(len(rows) >= 3, "missing interface table")
    names = []
    for row in rows[2:]:
        name, sep, counters = row.partition(b":")
        require(bool(sep) and len(counters.split()) == 16,
                "invalid interface row")
        names.append(name.strip())
    require(names == [b"lo"], "non-loopback interfaces present")
    # Both processes are waiting on pipes, not accepting requests.
    # Inspect every descriptor, including stdio, and reject any socket.
    with os.scandir(directory / "fd") as entries:
        for index, entry in enumerate(entries):
            require(index < 4096 and entry.name.isascii() and entry.name.isdigit(),
                    "unexpected descriptor inventory")
            require(not os.readlink(entry.path).startswith("socket:"),
                    "inherited or unexpected socket descriptor")
    with (directory / "ns/net").open("rb") as current:
        require(network._namespace_key(current.fileno()) == network._namespace_key(target),
                "network namespace changed during status inspection")


MEMORY_MIB = 512
CPU_EQUIVALENTS = 1
TASK_LIMIT = 128


def fixture_profile():
    raw = json.loads(profile(b"weights"))
    raw["limits"]["ram_mib"] = MEMORY_MIB
    raw["limits"]["cpu_threads"] = CPU_EQUIVALENTS
    return json.dumps(raw).encode("utf-8")


def exercise_local_http(expected_runtime_sha256, host_pid, memory_group_path=None):
    """Synthetic response with real TCP and pinned process observation."""
    from backend import lean_local_process_version as observe
    from backend import lean_local_version_transport as wire

    errors = []
    accepted = threading.Event()
    # The host supervisor remains alive throughout the fixture. The descriptors
    # are opened from its procfs entry and the child's own network namespace.
    with open(f"/proc/{host_pid}/ns/net", "rb") as host, \
         open("/proc/self/ns/net", "rb") as target, \
         socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        host_key = network._namespace_key(host.fileno())
        target_key = network._namespace_key(target.fileno())
        require(host_key != target_key, "fixture namespace is not separate")
        listener.bind(("127.0.0.1", 11434))
        listener.listen(1)
        listener.settimeout(3)

        def server():
            try:
                connection, _ = listener.accept()
                with connection:
                    connection.settimeout(5)
                    accepted.set()
                    request = bytearray()
                    while b"\r\n\r\n" not in request:
                        part = connection.recv(256)
                        require(bool(part), "incomplete fixture request")
                        request.extend(part)
                        require(len(request) <= 1024, "oversized fixture request")
                    require(bytes(request) == wire._REQUEST, "unexpected version request")
                    body = b'{"version":"0.1.2"}'
                    response = (b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
                                + b"Content-Length: " + str(len(body)).encode("ascii")
                                + b"\r\nConnection: close\r\n\r\n" + body)
                    connection.sendall(response)
            except Exception as exc:
                errors.append(str(exc))

        worker = threading.Thread(target=server, daemon=True)
        worker.start()
        try:
            with socket.create_connection(("127.0.0.1", 11434), timeout=3) as client:
                require(accepted.wait(3), "fixture peer did not accept connection")
                result = observe.observe_version(
                    fixture_profile(), client, pid=os.getpid(),
                    expected_runtime_sha256=expected_runtime_sha256,
                    host_netns_fd=host.fileno(), runtime_netns_fd=target.fileno(),
                    outer_deadline=time.monotonic() + 5,
                    memory_group_path=memory_group_path)
                require(client.fileno() == -1, "observer did not consume connection")
            require(result["status"] == "version_reply_with_process_observation",
                    "isolated pinned version response failed: " + str(result["error"]))
            require(result["process_executable_sha256"] == expected_runtime_sha256,
                    "unexpected executable digest")
            require(result["process_observed_across_exchange"] is True and
                    result["peer_descriptor_observed_before_exchange"] is True and
                    result["peer_socket_inode"] > 0, "missing process or TCP evidence")
            require(result["network_namespace_observed_across_exchange"] is True and
                    result["network_namespace_identity"] == target_key,
                    "missing namespace evidence around HTTP")
            require(network._namespace_key(host.fileno()) == host_key and
                    network._namespace_key(target.fileno()) == target_key,
                    "namespace descriptor identity changed")
            if memory_group_path is not None:
                info = memory_group_path.stat()
                require(result["memory_group_observed_across_exchange"] is True and
                        result["memory_group_identity"] == (info.st_dev, info.st_ino) and
                        result["memory_limit_bytes"] == MEMORY_MIB * 1024**2,
                        "missing integrated cgroup evidence")
                require((result["cpu_quota_us"], result["cpu_period_us"]) == (100000, 100000),
                        "missing integrated CPU quota evidence")
                require(result["limits_enforced"] is False, "unexpected limits authority")
            require(result["reported_version"] == "0.1.2", "wrong fixture version")
            for flag in ("offline_verified", "runtime_verified", "runtime_version_verified",
                         "available", "execution_allowed", "model_called", "certificate",
                         "peer_process_bound", "external_transfer_allowed"):
                require(result[flag] is False, "unexpected authority: " + flag)
        finally:
            worker.join(timeout=4)
        require(not worker.is_alive() and not errors, "fixture server failed: " + repr(errors))


def build_exec_fixture(directory, *, supervised=False):
    """Compile a tiny CI-only ELF; never download or execute Ollama."""
    compiler = shutil.which("cc")
    require(compiler is not None, "missing fixture C compiler")
    source = directory / "fixture.c"
    executable = directory / "fixture"
    if supervised:
        from scripts.lean_supervised_exec_fixture import C_SOURCE
    source.write_text(C_SOURCE if supervised else r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
int main(int argc, char **argv) {
    const char *host = getenv("OLLAMA_HOST");
    const char *cloud = getenv("OLLAMA_NO_CLOUD");
    const char *models = getenv("OLLAMA_MODELS");
    if (argc != 2 || strcmp(argv[1], "serve") || !host ||
        strcmp(host, "127.0.0.1:11434") || !cloud || strcmp(cloud, "1") ||
        !models || getenv("HTTP_PROXY") || getenv("LD_PRELOAD")) return 21;
    char path[8192], payload[8];
    if (snprintf(path, sizeof(path), "%s/blobs/sha256-9a129038d9a00aed0cf6a7ea059ca50a813449061ab87848cf1a13eafdf33b2c", models)
        >= sizeof(path)) return 24;
    FILE *blob = fopen(path, "rb");
    if (!blob) return 25;
    size_t count = fread(payload, 1, sizeof(payload), blob);
    int failed = ferror(blob);
    fclose(blob);
    if (failed || count != 7 || memcmp(payload, "weights", 7)) return 26;
    errno = 0;
    blob = fopen(path, "ab");
    if (blob || errno != EROFS) { if (blob) fclose(blob); return 27; }
    if (snprintf(path, sizeof(path), "%s/write-probe", models) >= sizeof(path)) return 28;
    errno = 0;
    blob = fopen(path, "wb");
    if (blob || errno != EROFS) { if (blob) fclose(blob); return 29; }
    puts("ATLAS_EXEC_READY");
    fflush(stdout);
    return getchar() == EOF ? 0 : 22;
}
''', encoding="ascii")
    subprocess.run([compiler, "-O2", "-o", str(executable), str(source)],
                   check=True, timeout=15)
    with executable.open("rb") as stream:
        pin = hashlib.file_digest(stream, "sha256").hexdigest()
    (directory / "home").mkdir(mode=0o700)
    (directory / "models").mkdir(mode=0o700)
    # Synthetic bytes only: exercise the exact launch-store binding, not a model.
    from tests.test_lean_local_manifest import fixture
    models = directory / "models"
    manifest_dir = models / "manifests/registry.ollama.ai/library/fixture"
    manifest_dir.mkdir(parents=True)
    (manifest_dir / "q4").write_bytes(json.dumps(fixture()).encode("utf-8"))
    (models / "blobs").mkdir()
    for data in (b"config", b"weights", b"license"):
        (models / "blobs" / ("sha256-" + hashlib.sha256(data).hexdigest())).write_bytes(data)
    return pin


def exercise_pinned_exec(directory, pin, host_pid, memory_group):
    """Actually replace a child image and observe the resulting ELF."""
    from backend import lean_local_process_identity as identity
    child_code = r"""
import os, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from backend import lean_local_runtime_binary as binary
from scripts.lean_native_netns_ci import fixture_profile, TASK_LIMIT
directory = Path(sys.argv[2])
exe = directory / "fixture"
with exe.open("rb") as f, open("/proc/" + sys.argv[4] + "/ns/net", "rb") as host, \
     open("/proc/self/ns/net", "rb") as target:
    root = os.open(directory / "models", os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
    try:
        result = binary.exec_pinned_ollama(
            fixture_profile(), f.fileno(), expected_runtime_sha256=sys.argv[3],
            executable=str(exe), models=str(directory / "models"),
            private_home=str(directory / "home"), host_netns_fd=host.fileno(),
            runtime_netns_fd=target.fileno(), memory_group_path=Path(sys.argv[5]),
            model_root_fd=root, expected_manifest_sha256=sys.argv[6],
            expected_task_limit=int(sys.argv[7]) if len(sys.argv) > 7 else TASK_LIMIT)
    finally:
        os.close(root)
    print(result["error"], flush=True)
sys.exit(23)
"""
    command = [sys.executable, "-I", "-c", child_code,
               str(Path(__file__).resolve().parents[1]), str(directory)]
    manifest_pin = hashlib.sha256(
        (directory / "models/manifests/registry.ollama.ai/library/fixture/q4").read_bytes()).hexdigest()
    args = [str(host_pid), str(memory_group), manifest_pin]
    bad_limit = subprocess.run(command + [pin] + args + [str(TASK_LIMIT + 1)],
                               cwd=directory / "home", input=b"", stdout=subprocess.PIPE, timeout=10)
    require(bad_limit.returncode == 23 and bad_limit.stdout.strip() == b"task_group_control_mismatch",
            "wrong task cap reached exec: " + repr(bad_limit.stdout))
    bad = subprocess.run(command + ["0" * 64] + args, cwd=directory / "home",
                         input=b"", stdout=subprocess.PIPE, timeout=10)
    require(bad.returncode == 23 and bad.stdout.strip() == b"runtime_binary_digest_mismatch",
            "wrong ELF pin not rejected: " + repr(bad.stdout))
    bad_store = subprocess.run(command + [pin] + args[:-1] + ["0" * 64],
                               cwd=directory / "home", input=b"", stdout=subprocess.PIPE, timeout=10)
    require(bad_store.returncode == 23 and bad_store.stdout.strip() == b"manifest_invalid",
            "wrong store pin reached exec: " + repr(bad_store.stdout))
    with subprocess.Popen(command + [pin] + args, cwd=directory / "home",
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as child:
        try:
            require(bool(select.select([child.stdout], [], [], 10)[0]), "ELF not ready")
            require(child.stdout.readline(128).strip() == b"ATLAS_EXEC_READY",
                    "descriptor exec did not reach ELF")
            result = identity.verify_process_executable(
                fixture_profile(), pid=child.pid, expected_runtime_sha256=pin,
                outer_deadline=time.monotonic() + 5)
            require(result["status"] == "process_executable_snapshot_verified",
                    "post-exec identity failed: " + str(result["error"]))
            from backend import lean_local_store as store
            # Inspect the mount as seen through the running process's root,
            # rather than the supervisor's writable host-side directory.
            runtime_models = f"/proc/{child.pid}/root{directory}/models"
            root = os.open(runtime_models, os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
            try:
                observed_store = store.verify_store(
                    fixture_profile(), root_fd=root, expected_manifest_sha256=manifest_pin,
                    require_read_only=True, outer_deadline=time.monotonic() + 5)
                require(observed_store["status"] == "store_snapshot_verified"
                        and observed_store["store_read_only_observed"],
                        "running ELF store mount not read-only")
            finally:
                os.close(root)
            with open(f"/proc/{host_pid}/ns/net", "rb") as host, \
                 open("/proc/self/ns/net", "rb") as target:
                observed = network.observe_network_namespace(
                    fixture_profile(), pid=child.pid, host_netns_fd=host.fileno(),
                    runtime_netns_fd=target.fileno())
                require(observed["status"] == "network_namespace_snapshot_observed",
                        "post-exec namespace mismatch")
            memory = lean_cgroup.observe_process_memory_group(
                child.pid, memory_group, MEMORY_MIB, cpu_equivalents=CPU_EQUIVALENTS, task_limit=TASK_LIMIT)
            require(memory["status"] == "memory_group_snapshot_observed" and memory['task_limit'] == TASK_LIMIT,
                    "post-exec cgroup mismatch")
        finally:
            child.stdin.close()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait(timeout=5)
                raise
        require(child.returncode == 0, "ELF fixture failed")


def check_gpu_device_paths(root):
    """Reject common GPU device paths; not a comprehensive device attestation."""
    names = {path.name for path in (root / "dev").iterdir()}
    unexpected = sorted(name for name in names
                        if name in {"dri", "kfd", "dxg", "accel"}
                        or name.startswith(("nvidia", "nvgpu", "amdgpu")))
    require(not unexpected, "GPU device paths visible: " + repr(unexpected))


def check_smoke_filesystem(root, executable, directory):
    """Observe selected mount write flags, not comprehensive filesystem isolation."""
    def inside(path):
        return root / str(path).lstrip("/")
    for path in ("/etc", "/usr", executable, Path(__file__).resolve().parents[1]):
        require(os.statvfs(inside(path)).f_flag & os.ST_RDONLY,
                "expected read-only smoke mount: " + str(path))
    for path in (directory, directory / "home", directory / "models"):
        require(not os.statvfs(inside(path)).f_flag & os.ST_RDONLY,
                "expected writable private smoke mount: " + str(path))


def check_smoke_seccomp(pid):
    """Sample all currently visible runtime threads, not continuous coverage."""
    tasks = Path("/proc") / str(pid) / "task"
    names = sorted(p.name for p in tasks.iterdir())
    require(0 < len(names) <= 4096, "invalid runtime thread inventory")
    for name in names:
        with (tasks / name / "status").open("rb") as stream:
            raw = stream.read(65537)
        require(len(raw) <= 65536, "oversized runtime thread status")
        fields = {}
        for line in raw.splitlines():
            key, sep, value = line.partition(b":")
            if sep and key in {b"Seccomp", b"Seccomp_filters", b"NoNewPrivs"}:
                require(key not in fields, "duplicate seccomp status field")
                fields[key] = value.strip()
        require(fields.get(b"Seccomp") == b"2" and fields.get(b"NoNewPrivs") == b"1"
                and fields.get(b"Seccomp_filters", b"").isdigit()
                and int(fields[b"Seccomp_filters"]) >= 1,
                "runtime thread missing seccomp filter mode")


def ipc_key(pid="self"):
    """Read the nsfs identity of a live process, not its IPC contents."""
    info = os.stat(f"/proc/{pid}/ns/ipc")
    return f"{info.st_dev}:{info.st_ino}"


def executable_map_files(raw):
    """Bounded CI-only inventory of file-backed executable mappings."""
    require(len(raw) <= 1024 * 1024, "oversized runtime mapping inventory")
    rows = raw.splitlines()
    require(len(rows) <= 4096, "too many runtime mappings")
    files = {}
    for row in rows:
        parts = row.split(None, 5)
        require(len(parts) >= 5, "malformed runtime mapping")
        permissions = parts[1]
        if b"x" not in permissions:
            continue
        require(b"w" not in permissions, "writable executable mapping")
        # Kernel-provided vdso/vsyscall are not library files.
        if len(parts) == 6 and parts[5] in (b"[vdso]", b"[vsyscall]"):
            continue
        require(len(parts) == 6 and parts[5].startswith(b"/")
                and not parts[5].endswith(b" (deleted)"), "unbacked executable mapping")
        major, minor = parts[3].split(b":")
        identity = (int(major, 16), int(minor, 16), int(parts[4]))
        path = os.fsdecode(parts[5])
        require(path not in files or files[path] == identity, "conflicting mapped file")
        files[path] = identity
    require(files, "no executable mapping files")
    return files


def pin_smoke_dependencies(executable, deadline):
    """Measure trusted host files BEFORE launch; not publisher attestation.

    Fixed CPU smoke scope only. An unlisted executable mapping must fail.
    These measurements are not a production dependency lock or permission
    to trust arbitrary files selected by an already running process.
    """
    from backend import lean_local_artifact as artifact
    candidates = [Path(executable)]
    directory = Path("/usr/lib/x86_64-linux-gnu")
    candidates.extend(directory / name for name in (
        "libc.so.6", "libm.so.6", "libpthread.so.0", "libdl.so.2", "librt.so.1",
        "libstdc++.so.6", "libgcc_s.so.1", "libresolv.so.2", "ld-linux-x86-64.so.2"))
    pins = {}
    for candidate in candidates:
        path = candidate.resolve(strict=True)
        with path.open("rb") as stream:
            initial = os.fstat(stream.fileno())
            require(stat.S_ISREG(initial.st_mode) and 0 < initial.st_size <= 512 * 1024**2,
                    "invalid dependency baseline file")
            digest = hashlib.sha256()
            remaining = initial.st_size
            while remaining:
                require(time.monotonic() < deadline, "dependency baseline timeout")
                data = stream.read(min(1024**2, remaining))
                require(data, "dependency baseline truncated")
                remaining -= len(data)
                digest.update(data)
            require(not stream.read(1)
                    and artifact._snapshot(os.fstat(stream.fileno())) == artifact._snapshot(initial)
                    and artifact._snapshot(path.stat()) == artifact._snapshot(initial),
                    "dependency baseline changed")
            require(time.monotonic() < deadline, "dependency baseline timeout")
            pins[str(path)] = digest.hexdigest()
    return pins


def check_smoke_executable_maps(pid, deadline, pins, raw_profile):
    """Match mapped bytes to prelaunch host pins; publisher remains unverified."""
    from backend import lean_local_runtime_binary as binary
    with open(f"/proc/{pid}/maps", "rb") as stream:
        files = executable_map_files(stream.read(1024 * 1024 + 1))
    for path, (major, minor, inode) in files.items():
        require(path in pins, "unlisted executable dependency: " + path)
        require(time.monotonic() < deadline, "mapping observation timeout")
        with open(f"/proc/{pid}/root{path}", "rb") as stream:
            info = os.fstat(stream.fileno())
            require((os.major(info.st_dev), os.minor(info.st_dev), info.st_ino)
                    == (major, minor, inode), "mapped file identity mismatch")
            require(bool(os.fstatvfs(stream.fileno()).f_flag & os.ST_RDONLY),
                    "executable mapping backed by writable mount")
            checked = binary.verify_runtime_binary(
                raw_profile, stream.fileno(), expected_runtime_sha256=pins[path],
                outer_deadline=deadline)
            require(checked["status"] == "runtime_binary_integrity_verified",
                    "executable dependency integrity failed: " + str(checked["error"]))
    return len(files)


def exercise_ollama_version(executable, pin, version, directory, host_pid, memory_group):
    """Opt-in, trusted local binary only. Empty model store, GET /api/version."""
    from backend import lean_local_process_version as observe
    from backend import lean_local_tcp_peer as peer
    from backend import lean_local_runtime as runtime

    raw = json.loads(fixture_profile())
    raw["runtime_version"] = version
    raw["limits"]["timeout_seconds"] = 60
    raw = json.dumps(raw).encode("utf-8")
    require(runtime.validate_profile(raw)["status"] == "profile_validated",
            "invalid expected Ollama version")
    service_ipc = ipc_key(host_pid)
    require(ipc_key() == service_ipc, "fixture did not inherit service IPC namespace")
    check_gpu_device_paths(Path("/"))
    check_smoke_filesystem(Path("/"), executable, directory)
    with tempfile.TemporaryFile(dir=directory / "home") as probe:
        require(probe.write(b"private") == 7, "private home write failed")
    deadline = time.monotonic() + 60
    dependency_pins = pin_smoke_dependencies(executable, deadline)
    print("ATLAS_DEPENDENCY_BASELINE: " + json.dumps(dependency_pins, sort_keys=True),
          file=sys.stderr, flush=True)
    child_code = r"""
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from backend import lean_local_runtime_binary as binary
from scripts.lean_smoke_socket_filter import install_and_probe, probe_exec_filter
from scripts.lean_native_netns_ci import TASK_LIMIT
try:
    probe_exec_filter()
except RuntimeError:
    pass
else:
    raise RuntimeError("unfiltered exec probe unexpectedly accepted")
install_and_probe()
directory = Path(sys.argv[2])
exe = Path(sys.argv[3])
with exe.open("rb") as f, open("/proc/" + sys.argv[5] + "/ns/net", "rb") as host, open("/proc/self/ns/net", "rb") as target:
    result = binary.exec_pinned_ollama(
        sys.argv[7].encode("utf-8"), f.fileno(), expected_runtime_sha256=sys.argv[4],
        executable=str(exe), models=str(directory / "models"),
        private_home=str(directory / "home"), host_netns_fd=host.fileno(),
        runtime_netns_fd=target.fileno(), memory_group_path=Path(sys.argv[6]),
        outer_deadline=float(sys.argv[8]), expected_task_limit=TASK_LIMIT)
    print(result["error"], file=sys.stderr, flush=True)
sys.exit(23)
"""
    command = [sys.executable, "-I", "-c", child_code,
               str(Path(__file__).resolve().parents[1]), str(directory),
               executable, pin, str(host_pid), str(memory_group),
               raw.decode("utf-8"), str(deadline)]
    # Drain output continuously into a fixed-size ring. Never let a verbose
    # runtime block on a full pipe or accumulate an unbounded log.
    chunks = deque(maxlen=16)
    def drain(stream):
        while True:
            data = stream.read1(1024)
            if not data:
                return
            chunks.append(data)

    with subprocess.Popen(command, cwd=directory / "home", stdin=subprocess.DEVNULL,
                          stdout=subprocess.DEVNULL, stderr=subprocess.PIPE) as child:
        reader = threading.Thread(target=drain, args=(child.stderr,), daemon=True)
        reader.start()
        try:
            with ExitStack() as stack:
                host = stack.enter_context(open(f"/proc/{host_pid}/ns/net", "rb"))
                target = stack.enter_context(open("/proc/self/ns/net", "rb"))
                client = None
                while time.monotonic() < deadline:
                    require(child.poll() is None, f"Ollama exited before version exchange: {child.returncode}")
                    try:
                        client = socket.create_connection(("127.0.0.1", 11434),
                                                          timeout=min(0.5, max(0.001, deadline-time.monotonic())))
                        break
                    except (ConnectionRefusedError, TimeoutError):
                        time.sleep(0.05)
                require(client is not None, "Ollama listener startup timeout")
                with client:
                    # accept() can lag behind connect(); only sample, send no
                    # HTTP until the actual peer descriptor has been observed.
                    while time.monotonic() < deadline:
                        require(child.poll() is None, f"Ollama exited before accepting connection: {child.returncode}")
                        sampled = peer.observe_tcp_peer(raw, client, pid=child.pid,
                                                        outer_deadline=deadline)
                        if sampled["status"] == "peer_descriptor_snapshot_observed":
                            break
                        if sampled["error"] not in ("peer_inode_missing", "peer_descriptor_not_found",
                                                     "peer_tuple_not_unique", "peer_snapshot_changed"):
                            raise RuntimeError("Ollama peer check: " + str(sampled["error"]))
                        time.sleep(0.02)
                    else:
                        raise RuntimeError("Ollama accept timeout")
                    check_smoke_seccomp(child.pid)
                    check_smoke_executable_maps(child.pid, deadline, dependency_pins, raw)
                    require(ipc_key(child.pid) == service_ipc, "Ollama IPC namespace mismatch before HTTP")
                    result = observe.observe_version(
                        raw, client, pid=child.pid, expected_runtime_sha256=pin,
                        host_netns_fd=host.fileno(), runtime_netns_fd=target.fileno(),
                        memory_group_path=memory_group, outer_deadline=deadline)
                require(result["status"] == "version_reply_with_process_observation",
                        "Ollama version exchange failed: " + str(result["error"]))
                check_smoke_seccomp(child.pid)
                check_smoke_executable_maps(child.pid, deadline, dependency_pins, raw)
                require(ipc_key(child.pid) == service_ipc and ipc_key() == service_ipc,
                        "Ollama IPC namespace mismatch after HTTP")
                process_root = Path("/proc") / str(child.pid) / "root"
                check_gpu_device_paths(process_root)
                check_smoke_filesystem(process_root, executable, directory)
                require(result["reported_version"] == version
                        and result["network_namespace_observed_across_exchange"]
                        and result["memory_group_observed_across_exchange"],
                        "missing Ollama version or isolation snapshots")
                for flag in ("offline_verified", "available", "execution_allowed",
                             "model_called", "external_transfer_allowed", "certificate"):
                    require(result[flag] is False, "unexpected authority: " + flag)
        finally:
            if child.poll() is None:
                child.terminate()
                try:
                    child.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait(timeout=5)
            reader.join(timeout=2)
            # repr escapes control characters and newlines from runtime output;
            # CI cannot interpret them as commands. Empty model store only.
            print("OLLAMA_SMOKE_DIAGNOSTIC:", repr(b"".join(list(chunks))[-8192:]),
                  file=sys.stderr, flush=True)
            require(not reader.is_alive(), "Ollama retained diagnostic pipe after exit")


def main():
    args = sys.argv[1:]
    supervised = args == ["--supervised"]
    smoke = None
    if len(args) == 4 and args[0] == "--ollama-smoke":
        from backend import lean_local_runtime as runtime
        exe, pin, version = args[1:]
        require(Path(exe).is_absolute() and Path(exe).resolve(strict=True) == Path(exe),
                "provide canonical absolute Ollama binary path")
        require(runtime._match(runtime._SHA, pin), "independent SHA-256 pin required")
        require(runtime._match(runtime._VERSION, version) and len(version) <= 48,
                "exact expected Ollama version required")
        host_ipc = os.environ.get("ATLAS_SMOKE_HOST_IPC", "")
        require(len(host_ipc.split(":")) == 2 and all(x.isascii() and x.isdigit() for x in host_ipc.split(":")),
                "host IPC namespace identity required for smoke")
        require(ipc_key() != host_ipc, "service IPC namespace is not separate from runner")
        smoke = (exe, pin, version)
    else:
        require(args in ([], ["--memory-group"], ["--supervised"]), "invalid fixture options")
    use_memory_group = args in (["--memory-group"], ["--supervised"]) or smoke is not None
    require(sys.platform == "linux" and os.getuid() != 0,
            "native namespace test requires non-root Linux")
    require(network.identity.supported(), "pidfd/procfs unavailable")
    sudo, unshare, setpriv, ip = (shutil.which(name) for name in ("sudo", "unshare", "setpriv", "ip"))
    require(all((sudo, unshare, setpriv, ip)), "missing native test prerequisites")
    # Only the fixed utility commands run with elevated privileges; Python
    # runs after setpriv drops uid/gid, supplementary groups and capabilities.
    child_code = """
import os, socket, subprocess, sys
from pathlib import Path
sys.path.insert(0, sys.argv[2])
from scripts.lean_native_netns_ci import exercise_local_http, exercise_pinned_exec, exercise_ollama_version
memory_group = Path(sys.argv[5]) if sys.argv[5] else None
if memory_group is not None:
    (memory_group / "cgroup.procs").write_text(str(os.getpid()), encoding="ascii")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
    probe.settimeout(2)
    probe_result = probe.connect_ex(('127.0.0.1', int(sys.argv[1])))
# Never bind the synthetic HTTP listener in the real Ollama namespace:
# closing its TCP connection can leave port 11434 in TIME_WAIT.
if len(sys.argv) == 10 and sys.argv[8] == "--supervised":
    from scripts.lean_supervised_exec_fixture import exercise
    exercise(Path(sys.argv[6]), int(sys.argv[4]), memory_group, sys.argv[9])
elif len(sys.argv) == 11:
    exercise_ollama_version(*sys.argv[8:11], Path(sys.argv[6]), int(sys.argv[4]), memory_group)
else:
    exercise_local_http(sys.argv[3], int(sys.argv[4]), memory_group)
    if memory_group is not None:
        exercise_pinned_exec(Path(sys.argv[6]), sys.argv[7], int(sys.argv[4]), memory_group)
with subprocess.Popen(
    [sys.executable, "-I", "-c", "import sys; sys.stdin.buffer.read()"],
    stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
) as descendant:
    try:
        print(os.getpid(), os.getuid(), os.geteuid(), descendant.pid, probe_result, 1, flush=True)
        sys.stdin.buffer.read()
    finally:
        descendant.stdin.close()
        try:
            descendant.wait(timeout=5)
        except subprocess.TimeoutExpired:
            descendant.kill()
            descendant.wait(timeout=5)
            raise
    if descendant.returncode != 0:
        raise RuntimeError("descendant failed")
"""
    # Bring up only loopback in the new namespace before dropping privileges.
    # The shell source is fixed; command paths and arguments remain positional.
    command = [sudo, "-n", unshare, "--mount", "--propagation", "private", "--net", "--", "/bin/sh", "-ec",
               '"$1" link set dev lo up; shift; models=$1; shift; '
               'if [ -n "$models" ]; then mount --bind "$models" "$models"; '
               'mount -o remount,bind,ro "$models"; '
               'if [ -f "${models%/models}/prepared.json" ]; then '
               'exe="${models%/models}/fixture"; mount --bind "$exe" "$exe"; '
               'mount -o remount,bind,ro "$exe"; '
               'mount --bind /usr/lib /usr/lib; mount -o remount,bind,ro /usr/lib; fi; fi; exec "$@"',
               "atlas-netns", ip, "", setpriv,
               "--reuid", str(os.getuid()), "--regid", str(os.getgid()),
               "--clear-groups", "--bounding-set=-all", "--inh-caps=-all",
               "--ambient-caps=-all", "--no-new-privs",
               sys.executable, "-I", "-c", child_code]
    # Pin the trusted fixture interpreter on the host before launching it.
    with open("/proc/self/exe", "rb") as executable:
        expected_runtime_sha256 = hashlib.file_digest(executable, "sha256").hexdigest()
    with ExitStack() as stack:
        fixture_dir = None
        fixture_pin = ""
        if use_memory_group:
            fixture_dir = Path(stack.enter_context(tempfile.TemporaryDirectory())).resolve()
            if smoke is None:
                fixture_pin = build_exec_fixture(fixture_dir, supervised=supervised)
                if supervised:
                    source = b"fixed synthetic source, never a library theorem"
                    (fixture_dir / "source.txt").write_bytes(source)
                    manifest = fixture_dir / "models/manifests/registry.ollama.ai/library/fixture/q4"
                    prepared = dict(runtime_pin=fixture_pin,
                                    manifest_pin=hashlib.sha256(manifest.read_bytes()).hexdigest(),
                                    source_pin=hashlib.sha256(source).hexdigest(),
                                    input=source.decode("ascii"),
                                    dependencies=pin_smoke_dependencies(
                                        fixture_dir / "fixture", time.monotonic() + 10))
            else:
                (fixture_dir / "home").mkdir(mode=0o700)
                (fixture_dir / "models").mkdir(mode=0o700)
        group = (lean_cgroup.ProcessGroup.create(MEMORY_MIB, cpu_equivalents=CPU_EQUIVALENTS,
                                                task_limit=TASK_LIMIT)
                 if use_memory_group else None)
        if group is not None:
            def clean_group():
                require(not group.kill_and_remove(), "unexpected surviving cgroup processes")
            stack.callback(clean_group)
        host = os.open("/proc/self/ns/net", os.O_RDONLY | os.O_CLOEXEC)
        stack.callback(os.close, host)
        listener = stack.enter_context(socket.socket(socket.AF_INET, socket.SOCK_STREAM))
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        listener.settimeout(2)
        port = listener.getsockname()[1]
        # Positive host control before launching the isolated process.
        with socket.create_connection(("127.0.0.1", port), timeout=2):
            accepted, _ = listener.accept()
            accepted.close()
        # Deliberately pass a live host listener to sudo. It must not survive
        # into the restricted Python processes. This is a fixed CI fixture.
        command[command.index(ip) + 1] = (str(fixture_dir / "models")
                                          if use_memory_group and smoke is None else "")
        if supervised:
            prepared["deadline"] = time.monotonic() + 20
            info = group.path.parent.stat()
            prepared["service"] = dict(path=str(group.path.parent), identity=[info.st_dev, info.st_ino])
            prepared_bytes = json.dumps(prepared).encode("ascii")
            (fixture_dir / "prepared.json").write_bytes(prepared_bytes)
        with subprocess.Popen(command + [str(port), str(Path(__file__).resolve().parents[1]),
                                             expected_runtime_sha256, str(os.getpid()),
                                             str(group.path) if group is not None else "",
                                             str(fixture_dir) if fixture_dir is not None else "", fixture_pin]
                              + (list(smoke) if smoke is not None else
                                 ["--supervised", hashlib.sha256(prepared_bytes).hexdigest()] if supervised else []),
                              stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, stderr=None, text=False,
                              pass_fds=(listener.fileno(),)) as child:
            try:
                require(bool(select.select([child.stdout], [], [], 80 if smoke is not None else 25 if supervised else 10)[0]),
                        "namespace child did not report readiness")
                fields = child.stdout.readline(128).split()
                require(len(fields) == 6 and all(x.isdigit() for x in fields),
                        "invalid readiness message")
                pid, uid, euid, descendant_pid, probe_result, http_ok = map(int, fields)
                require(http_ok == 1, "isolated version HTTP not confirmed")
                require(probe_result in (errno.ECONNREFUSED, errno.ENETUNREACH,
                                         errno.EHOSTUNREACH),
                        "host loopback probe did not fail as expected")
                require(not select.select([listener], [], [], 0)[0],
                        "isolated process connected to host listener")
                require(pid > 0 and uid == euid == os.getuid() and uid != 0,
                        "namespace child did not drop privileges")
                target = os.open("/proc/" + str(pid) + "/ns/net",
                                 os.O_RDONLY | os.O_CLOEXEC)
                stack.callback(os.close, target)
                raw = fixture_profile()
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
                check_process_snapshot(pid, target)
                require(descendant_pid > 0 and descendant_pid != pid,
                        "invalid descendant PID")
                descendant_fd = os.pidfd_open(descendant_pid, 0)
                stack.callback(os.close, descendant_fd)
                require(not network.identity._exited(descendant_fd), "descendant exited")
                with (Path("/proc") / str(descendant_pid) / "status").open("rb") as stream:
                    status = stream.read(65537)
                require(len(status) <= 65536, "oversized descendant status")
                parents = [line.partition(b":")[2].split() for line in status.splitlines()
                           if line.startswith(b"PPid:")]
                require(parents == [[str(pid).encode("ascii")]], "wrong descendant parent")
                descendant_result = network.observe_network_namespace(
                    raw, pid=descendant_pid, host_netns_fd=host, runtime_netns_fd=target)
                require(descendant_result["status"] == "network_namespace_snapshot_observed",
                        "descendant escaped namespace")
                check_process_snapshot(descendant_pid, target)
                if group is not None:
                    info = group.path.stat()
                    for member in (pid, descendant_pid):
                        observed = lean_cgroup.observe_process_memory_group(
                            member, group.path, MEMORY_MIB, outer_deadline=time.monotonic() + 5,
                            cpu_equivalents=CPU_EQUIVALENTS)
                        require(observed["status"] == "memory_group_snapshot_observed" and
                                observed["memory_group_identity"] == (info.st_dev, info.st_ino) and
                                observed["member_pids"] == tuple(sorted((pid, descendant_pid))) and
                                observed["member_count"] == 2 and
                                (observed["cpu_quota_us"], observed["cpu_period_us"]) == (100000, 100000),
                                "cgroup member observation failed: " + str(observed["error"]))
                    outside = lean_cgroup.observe_process_memory_group(
                        os.getpid(), group.path, MEMORY_MIB)
                    require(outside["error"] == "memory_group_membership_mismatch",
                            "outside process accepted in cgroup")
                require(not network.identity._exited(descendant_fd), "descendant exited early")
                for result in (positive, negative, descendant_result):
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
            poller = select.poll()
            poller.register(descendant_fd, select.POLLIN)
            require(bool(poller.poll(1000)) and network.identity._exited(descendant_fd),
                    "descendant was not cleaned up")
    print("ATLAS_NATIVE_NETNS_OBSERVED: separate namespace, host mismatch rejected; offline unverified")
    print("ATLAS_NATIVE_NETNS_RESTRICTED_SNAPSHOT: loopback only, zero capabilities, no-new-privs; offline unverified")
    print("ATLAS_NATIVE_NETNS_DESCENDANT_OBSERVED: same namespace, restrictions, cleanup; offline unverified")
    print("ATLAS_NATIVE_NETNS_HOST_SOCKET_REJECTED: no socket descriptors, host listener unreachable; offline unverified")
    if supervised:
        print("ATLAS_NATIVE_SUPERVISED_ELF_HTTP: six backend controller cases passed; fixed synthetic response, no model")
    elif smoke is None:
        print("ATLAS_NATIVE_NETNS_HTTP_OBSERVED: real loopback wire reader, synthetic version response; offline unverified")
        print("ATLAS_NATIVE_NETNS_PINNED_HTTP_OBSERVED: fixture executable pin and TCP descriptor sampled; offline unverified")
        print("ATLAS_NATIVE_NETNS_BRACKETED_HTTP_OBSERVED: namespace sampled before and after version exchange; offline unverified")
        if use_memory_group:
            print("ATLAS_NATIVE_NETNS_CGROUP_HTTP_OBSERVED: same fixture process, network and memory snapshots; offline unverified")
            print("ATLAS_NATIVE_NETNS_CPU_HTTP_OBSERVED: CPU bandwidth sampled across HTTP; offline unverified")
            print("ATLAS_NATIVE_PINNED_ELF_EXEC_OBSERVED: synthetic ELF, wrong digest rejected, post-exec identity and controls observed")
            print("ATLAS_NATIVE_TASK_LIMIT_EXEC_OBSERVED: task cap checked before ELF exec, wrong cap rejected, post-exec cap observed")
            print("ATLAS_NATIVE_LAUNCH_STORE_OBSERVED: synthetic manifest and blobs bound to OLLAMA_MODELS before ELF exec; wrong manifest pin rejected; no model")
            print("ATLAS_NATIVE_STORE_READ_ONLY: private mount, append and create rejected with EROFS after exec; no model")
    if smoke is not None:
        print("ATLAS_NATIVE_OLLAMA_VERSION_OBSERVED: supplied binary, empty model store, version only; offline unverified")
        print("ATLAS_NATIVE_OLLAMA_GPU_PATHS_ABSENT: common GPU device paths absent before and during version smoke")
        print("ATLAS_NATIVE_OLLAMA_FS_WRITE_FLAGS_OBSERVED: selected host mounts read-only, private workspace writable")
        print("ATLAS_NATIVE_OLLAMA_IPC_SNAPSHOT_OBSERVED: separate service IPC namespace sampled before and after HTTP; offline unverified")
        print("ATLAS_NATIVE_OLLAMA_SOCKET_FILTER_PROBED: UNIX and VSOCK creation denied before exec; IPv4 permitted; offline unverified")
        print("ATLAS_NATIVE_OLLAMA_SOCKET_FILTER_THREAD_PROBED: socket and socketpair denied in installer and joined new thread before exec; offline unverified")
        print("ATLAS_NATIVE_OLLAMA_SOCKET_FILTER_EXEC_PROBED: socket and socketpair denied after fixed Python exec and in its new thread; offline unverified")
        print("ATLAS_NATIVE_OLLAMA_SECCOMP_THREADS_OBSERVED: visible threads in filter mode before and after HTTP; filter identity unverified")
        print("ATLAS_NATIVE_EXECUTABLE_MAPS_READ_ONLY: file-backed executable mappings sampled before and after HTTP; library authenticity unverified")
        print("ATLAS_NATIVE_DEPENDENCY_PINS_MATCHED: executable mapped bytes match fixed prelaunch host measurements before and after HTTP; publisher unverified")


if __name__ == "__main__":
    main()
