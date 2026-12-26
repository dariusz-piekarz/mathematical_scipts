"""Bounded Linux procfs observation of an established TCP peer's descriptor.

The trusted caller owns the connected socket and supplies a supervised PID
in a trusted procfs/PID namespace. This observes socket possession at samples,
not exclusive ownership, continuous possession, response authorship or isolation.
No HTTP, connect, process launch, model calls, or permission grants.
"""
from __future__ import annotations

import math
import os
import socket
import stat
import sys
import time
from contextlib import ExitStack

from backend import lean_local_process_identity as identity
from backend import lean_local_runtime as runtime
from backend import lean_local_version_transport as wire

MAX_TABLE_BYTES = 1024 * 1024
MAX_FD_ENTRIES = 4096


class _Rejected(Exception):
    pass


def _address(value):
    host, port = value
    return ("%08X:%04X" % (int.from_bytes(socket.inet_aton(host), sys.byteorder),
                          port)).encode("ascii")


def _match_rows(data, local, remote, client_inode):
    """Require unique established rows in both directions in the same table."""
    clients, peers = [], []
    for line in data.splitlines()[1:]:
        cols = line.split()
        if len(cols) < 10:
            raise _Rejected("peer_table_invalid")
        if (cols[1], cols[2]) not in ((local, remote), (remote, local)):
            continue
        if cols[3] != b"01" or not cols[9].isdigit() or len(cols[9]) > 20:
            raise _Rejected("peer_table_not_established")
        inode = int(cols[9])
        if inode <= 0:
            raise _Rejected("peer_inode_missing")
        (clients if (cols[1], cols[2]) == (local, remote) else peers).append(inode)
    if clients != [client_inode] or len(peers) != 1 or peers[0] == client_inode:
        raise _Rejected("peer_tuple_not_unique")
    return peers[0]


def observe_tcp_peer(raw_profile: bytes | None, connection: socket.socket, *, pid: int,
                     outer_deadline: float | None = None) -> dict:
    """Observe without consuming the socket; outer deadline can only shorten the budget."""
    checked = runtime.validate_profile(raw_profile)
    base = {**checked, "status": "blocked", "profile": None,
            "peer_descriptor_observed": False, "peer_socket_inode": None,
            "peer_process_bound": False, "runtime_version_verified": False}
    def reject(error):
        return {**base, "error": error}

    if checked["status"] != "profile_validated":
        return reject("profile_invalid")
    if type(pid) is not int or not 1 <= pid <= 2**31 - 1:
        return reject("invalid_process_id")
    if (not identity.supported() or os.scandir not in os.supports_fd
            or os.readlink not in os.supports_dir_fd):
        return reject("peer_platform_unsupported")
    if type(connection) is not socket.socket:
        return reject("peer_socket_required")
    deadline = time.monotonic() + checked["profile"]["limits"]["timeout_seconds"]
    if outer_deadline is not None:
        if type(outer_deadline) not in (int, float):
            return reject("invalid_deadline")
        try:
            if not math.isfinite(outer_deadline):
                return reject("invalid_deadline")
        except (ValueError, OverflowError):
            return reject("invalid_deadline")
        deadline = min(deadline, outer_deadline)
    if time.monotonic() >= deadline:
        return reject("peer_snapshot_timeout")
    try:
        with ExitStack() as stack:
            pidfd = os.pidfd_open(pid, 0)
            stack.callback(os.close, pidfd)

            def guard():
                if time.monotonic() >= deadline:
                    raise _Rejected("peer_snapshot_timeout")
                if identity._exited(pidfd):
                    raise _Rejected("process_exited")

            def open_dir(name, parent=None):
                guard()
                fd = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
                             | os.O_CLOEXEC, dir_fd=parent)
                stack.callback(os.close, fd)
                return fd

            def read_table(net):
                guard()
                fd = os.open("tcp", os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
                             | os.O_NONBLOCK, dir_fd=net)
                try:
                    data = bytearray()
                    while len(data) <= MAX_TABLE_BYTES:
                        guard()
                        part = os.read(fd, min(65536, MAX_TABLE_BYTES + 1 - len(data)))
                        if not part:
                            return bytes(data)
                        data.extend(part)
                    raise _Rejected("peer_table_too_large")
                finally:
                    os.close(fd)

            guard()
            if (connection.family != socket.AF_INET
                    or connection.getsockopt(socket.SOL_SOCKET, socket.SO_TYPE) != socket.SOCK_STREAM
                    or connection.getsockname()[0] != "127.0.0.1"
                    or connection.getpeername() != ("127.0.0.1", wire._PORT)):
                return reject("peer_socket_invalid")
            endpoints = (connection.getsockname(), connection.getpeername())
            if endpoints[0] == endpoints[1]:
                return reject("peer_socket_invalid")
            client = os.fstat(connection.fileno())
            if not stat.S_ISSOCK(client.st_mode) or client.st_ino <= 0:
                return reject("peer_socket_invalid")
            local, remote = map(_address, endpoints)
            process = open_dir("/proc/" + str(pid))
            net = open_dir("net", process)
            descriptors = open_dir("fd", process)
            peer = _match_rows(read_table(net), local, remote, client.st_ino)
            target = "socket:[%d]" % peer
            matched = None
            with os.scandir(descriptors) as entries:
                for count, entry in enumerate(entries, 1):
                    guard()
                    if count > MAX_FD_ENTRIES:
                        return reject("peer_descriptor_limit")
                    if not entry.name.isascii() or not entry.name.isdecimal():
                        continue
                    try:
                        link = os.readlink(entry.name, dir_fd=descriptors)
                    except FileNotFoundError:
                        continue
                    if link == target:
                        matched = entry.name
                        break
            if matched is None:
                return reject("peer_descriptor_not_found")
            if (_match_rows(read_table(net), local, remote, client.st_ino) != peer
                    or os.readlink(matched, dir_fd=descriptors) != target
                    or identity.artifact._snapshot(os.fstat(connection.fileno()))
                       != identity.artifact._snapshot(client)
                    or (connection.getsockname(), connection.getpeername()) != endpoints):
                return reject("peer_snapshot_changed")
            guard()
        if time.monotonic() >= deadline:
            return reject("peer_snapshot_timeout")
    except _Rejected as exc:
        return reject(str(exc))
    except (OSError, ValueError, OverflowError):
        return reject("peer_snapshot_io_error")
    return {**base, "status": "peer_descriptor_snapshot_observed",
            "peer_descriptor_observed": True, "peer_socket_inode": peer,
            "error": "runtime_attestation_required"}
