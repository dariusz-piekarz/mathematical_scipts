"""Observe a pinned Linux process across a bounded version exchange.

The trusted caller supplies the PID and an exclusively transferred fresh TCP
connection. Holding a pidfd prevents accepting PID reuse across the exchange.
A pre-request TCP descriptor snapshot links the observed PID to a sampled
established connection. It does NOT prove exclusive or continuous possession,
response authorship, isolation, unchanged exec, model identity or authorization.
"""
from __future__ import annotations

import math
import os
import socket
import time
from contextlib import ExitStack
from pathlib import Path

from backend import lean_cgroup as cgroup
from backend import lean_local_process_identity as identity
from backend import lean_local_network_namespace as network
from backend import lean_local_runtime as runtime
from backend import lean_local_tcp_peer as peer
from backend import lean_local_runtime_version as version
from backend import lean_local_version_transport as wire


def observe_version(raw_profile: bytes | None, connection: socket.socket, *,
                    pid: int, expected_runtime_sha256: str,
                    outer_deadline: float | None = None,
                    host_netns_fd: int | None = None,
                    runtime_netns_fd: int | None = None,
                    memory_group_path: Path | None = None) -> dict:
    """Consume the connection; suppress evidence on failure.

    A finite supervisor deadline may shorten, never extend, the profile budget.
    No hard interruption of blocking OS operations is promised.
    Optional paired trusted namespace descriptors add leader snapshots before
    and after HTTP, not proof of continuous isolation or socket provenance.
    An optional trusted cgroup path adds membership and memory snapshots,
    using the profile RAM limit and cpu_threads as aggregate CPU bandwidth.
    No thread-count, GPU or continuous containment proof.
    """
    base = version.validate_version_reply(raw_profile, b"", http_status=0,
                                          content_type="")
    base.update(process_observed_across_exchange=False,
                process_executable_sha256=None, peer_process_bound=False,
                peer_descriptor_observed_before_exchange=False, peer_socket_inode=None,
                network_namespace_observed_across_exchange=False,
                network_namespace_identity=None,
                memory_group_observed_across_exchange=False,
                memory_group_identity=None, memory_limit_bytes=None,
                cpu_quota_us=None, cpu_period_us=None)

    def reject(error):
        return {**base, "error": error}

    if type(connection) is not socket.socket:
        return reject("version_wire_socket_required")
    try:
        with ExitStack() as stack:
            stack.callback(connection.close)
            checked = runtime.validate_profile(raw_profile)
            if checked["status"] != "profile_validated":
                return reject("profile_invalid")
            if type(pid) is not int or not 1 <= pid <= 2**31 - 1:
                return reject("invalid_process_id")
            if not runtime._match(runtime._SHA, expected_runtime_sha256):
                return reject("runtime_digest_required")
            if not identity.supported():
                return reject("process_platform_unsupported")
            deadline = time.monotonic() + checked["profile"]["limits"]["timeout_seconds"]
            if outer_deadline is not None:
                try:
                    if type(outer_deadline) not in (int, float) or not math.isfinite(outer_deadline):
                        return reject("invalid_deadline")
                except (ValueError, OverflowError):
                    return reject("invalid_deadline")
                deadline = min(deadline, outer_deadline)
            if time.monotonic() >= deadline:
                return reject("process_version_timeout")
            pidfd = os.pidfd_open(pid, 0)
            stack.callback(os.close, pidfd)
            namespace_requested = host_netns_fd is not None or runtime_netns_fd is not None
            namespace_key = None
            if namespace_requested:
                if any(type(fd) is not int or not 0 <= fd <= 2**31 - 1
                       for fd in (host_netns_fd, runtime_netns_fd)):
                    return reject("namespace_descriptor_required")
                host = os.dup(host_netns_fd)
                stack.callback(os.close, host)
                target = os.dup(runtime_netns_fd)
                stack.callback(os.close, target)

            def namespace_snapshot():
                return network.observe_network_namespace(
                    raw_profile, pid=pid, host_netns_fd=host, runtime_netns_fd=target,
                    outer_deadline=deadline)

            memory_requested = memory_group_path is not None
            memory_key = None
            memory_bytes = None
            cpu_quota = cpu_period = None

            def memory_snapshot():
                return cgroup.observe_process_memory_group(
                    pid, memory_group_path, checked["profile"]["limits"]["ram_mib"],
                    outer_deadline=deadline,
                    cpu_equivalents=checked["profile"]["limits"]["cpu_threads"])

            def guard():
                if identity._exited(pidfd):
                    return "process_exited"
                if time.monotonic() >= deadline:
                    return "process_version_timeout"
                return None

            def snapshot():
                return identity.verify_process_executable(
                    raw_profile, pid=pid, expected_runtime_sha256=expected_runtime_sha256,
                    outer_deadline=deadline)

            error = guard()
            if error:
                return reject(error)
            first = snapshot()
            if first["status"] != "process_executable_snapshot_verified":
                return reject(first["error"])
            error = guard()
            if error:
                return reject(error)
            descriptor = peer.observe_tcp_peer(raw_profile, connection, pid=pid,
                                               outer_deadline=deadline)
            if descriptor["status"] != "peer_descriptor_snapshot_observed":
                return reject(descriptor["error"])
            error = guard()
            if error:
                return reject(error)
            if namespace_requested:
                before_namespace = namespace_snapshot()
                if before_namespace["status"] != "network_namespace_snapshot_observed":
                    return reject(before_namespace["error"])
                namespace_key = before_namespace["network_namespace_identity"]
                error = guard()
                if error:
                    return reject(error)
            if memory_requested:
                before_memory = memory_snapshot()
                if before_memory["status"] != "memory_group_snapshot_observed":
                    return reject(before_memory["error"])
                memory_key = before_memory["memory_group_identity"]
                memory_bytes = before_memory["memory_limit_bytes"]
                cpu_quota = before_memory["cpu_quota_us"]
                cpu_period = before_memory["cpu_period_us"]
                error = guard()
                if error:
                    return reject(error)
            # The wire layer consumes the socket and requires EOF. ESTABLISHED
            # cannot honestly be sampled after EOF; retain only pre-request evidence.
            observed = wire.read_connected_version(raw_profile, connection,
                                                   outer_deadline=deadline)
            error = guard()
            if error:
                return reject(error)
            if observed["status"] != "version_reply_matches_profile":
                return reject(observed["error"])
            last = snapshot()
            if last["status"] != "process_executable_snapshot_verified":
                return reject(last["error"])
            if (first["process_executable_sha256"] != last["process_executable_sha256"]
                    or first["process_executable_bytes"] != last["process_executable_bytes"]
                    or first["process_executable_file_identity"] != last["process_executable_file_identity"]):
                return reject("process_executable_changed")
            if namespace_requested:
                after_namespace = namespace_snapshot()
                if after_namespace["status"] != "network_namespace_snapshot_observed":
                    return reject(after_namespace["error"])
                if after_namespace["network_namespace_identity"] != namespace_key:
                    return reject("namespace_snapshot_changed")
            if memory_requested:
                after_memory = memory_snapshot()
                if after_memory["status"] != "memory_group_snapshot_observed":
                    return reject(after_memory["error"])
                if (after_memory["memory_group_identity"] != memory_key
                        or after_memory["memory_limit_bytes"] != memory_bytes
                        or after_memory["cpu_quota_us"] != cpu_quota
                        or after_memory["cpu_period_us"] != cpu_period):
                    return reject("memory_group_snapshot_changed")
            error = guard()
            if error:
                return reject(error)
        if time.monotonic() >= deadline:
            return reject("process_version_timeout")
    except (OSError, ValueError, OverflowError):
        return reject("process_version_io_error")
    return {**observed, "status": "version_reply_with_process_observation",
            "process_observed_across_exchange": True,
            "process_executable_sha256": first["process_executable_sha256"],
            "peer_descriptor_observed_before_exchange": True,
            "peer_socket_inode": descriptor["peer_socket_inode"],
            "network_namespace_observed_across_exchange": namespace_requested,
            "network_namespace_identity": namespace_key,
            "memory_group_observed_across_exchange": memory_requested,
            "memory_group_identity": memory_key, "memory_limit_bytes": memory_bytes,
            "cpu_quota_us": cpu_quota, "cpu_period_us": cpu_period,
            "peer_process_bound": False, "error": "runtime_attestation_required"}
