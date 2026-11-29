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

from backend import lean_local_process_identity as identity
from backend import lean_local_runtime as runtime
from backend import lean_local_tcp_peer as peer
from backend import lean_local_runtime_version as version
from backend import lean_local_version_transport as wire


def observe_version(raw_profile: bytes | None, connection: socket.socket, *,
                    pid: int, expected_runtime_sha256: str,
                    outer_deadline: float | None = None) -> dict:
    """Consume the connection; suppress evidence on failure.

    A finite supervisor deadline may shorten, never extend, the profile budget.
    No hard interruption of blocking OS operations is promised.
    """
    base = version.validate_version_reply(raw_profile, b"", http_status=0,
                                          content_type="")
    base.update(process_observed_across_exchange=False,
                process_executable_sha256=None, peer_process_bound=False,
                peer_descriptor_observed_before_exchange=False, peer_socket_inode=None)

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
            "peer_process_bound": False, "error": "runtime_attestation_required"}
