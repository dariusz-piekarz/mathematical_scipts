"""Bounded version HTTP read on a supervisor-owned connected socket.

This is only the wire layer. The caller must exclusively transfer a fresh
connection opened by a trusted supervisor in the intended isolated runtime
environment. Loopback addresses do NOT authenticate a process or isolation.
No connect, DNS, proxy, redirects, process launch, model calls or fallback.
"""
from __future__ import annotations

import math
import re
import socket
import time

from backend import lean_local_runtime as runtime
from backend import lean_local_runtime_version as version

_PORT = 11434
MAX_HEADER_BYTES = 4096
_REQUEST = (b"GET /api/version HTTP/1.1\r\nHost: 127.0.0.1:11434\r\n"
            b"Accept: application/json\r\nConnection: close\r\n\r\n")
_FIELD = re.compile(rb"[!#$%&'*+.^_\x60|~0-9A-Za-z-]+")
_STATUS = re.compile(rb"HTTP/1\.[01] ([0-9]{3}) [\x20-\x7e]*")


class _Rejected(Exception):
    pass


def _parse_head(header):
    lines = header.split(b"\r\n")
    match = _STATUS.fullmatch(lines[0])
    if not match:
        raise _Rejected("version_wire_status_invalid")
    if match[1] != b"200":
        raise _Rejected("version_http_status_invalid")
    fields = {}
    for line in lines[1:]:
        name, sep, value = line.partition(b":")
        name = name.lower()
        if (not sep or not _FIELD.fullmatch(name) or name in fields
                or any(c < 32 or c > 126 for c in value)):
            raise _Rejected("version_wire_header_invalid")
        fields[name] = value.strip(b" ")
    # Pilot accepts only fixed-length, unencoded responses; no chunking.
    if b"transfer-encoding" in fields or b"content-encoding" in fields:
        raise _Rejected("version_wire_encoding_unsupported")
    length = fields.get(b"content-length", b"")
    if not re.fullmatch(rb"[1-9][0-9]{0,3}", length):
        raise _Rejected("version_wire_length_invalid")
    size = int(length)
    if size > version.MAX_REPLY_BYTES:
        raise _Rejected("version_wire_length_invalid")
    return size, fields.get(b"content-type", b"").decode("ascii")


def read_connected_version(raw_profile: bytes | None, connection: socket.socket, *,
                           outer_deadline: float | None = None) -> dict:
    """Consume and close an exclusively transferred, fresh connected socket.

    A single monotonic deadline bounds send and all receive operations.
    A finite outer deadline may shorten, but never extend, the profile budget.
    This is not a hard interruption of OS operations or socket close.
    Reject incomplete responses, oversized headers, extra bytes and ambiguous
    framing. Require EOF because the request specifies Connection: close.
    The caller must not share the socket or change its mode concurrently.
    No successful result grants runtime, transport or execution authority.
    """
    base = version.validate_version_reply(raw_profile, b"", http_status=0,
                                          content_type="")

    def reject(error):
        return {**base, "error": error}

    if type(connection) is not socket.socket:
        return reject("version_wire_socket_required")
    try:
        with connection:
            checked = runtime.validate_profile(raw_profile)
            if checked["status"] != "profile_validated":
                return reject("profile_invalid")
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

            def remaining():
                budget = deadline - time.monotonic()
                if budget <= 0:
                    raise _Rejected("version_wire_timeout")
                return budget

            def receive(count):
                connection.settimeout(remaining())
                data = connection.recv(count)
                remaining()
                return data

            remaining()
            if (connection.family != socket.AF_INET
                    or connection.getsockopt(socket.SOL_SOCKET, socket.SO_TYPE) != socket.SOCK_STREAM
                    or connection.getsockname()[0] != "127.0.0.1"
                    or connection.getpeername() != ("127.0.0.1", _PORT)):
                return reject("version_wire_peer_invalid")
            connection.settimeout(remaining())
            connection.sendall(_REQUEST)
            remaining()
            received = bytearray()
            while b"\r\n\r\n" not in received:
                if len(received) >= MAX_HEADER_BYTES:
                    return reject("version_wire_header_too_large")
                part = receive(min(1024, MAX_HEADER_BYTES - len(received)))
                if not part:
                    return reject("version_wire_incomplete")
                received.extend(part)
            head, _, body = received.partition(b"\r\n\r\n")
            size, mime = _parse_head(bytes(head))
            if len(body) > size:
                return reject("version_wire_extra_bytes")
            while len(body) < size:
                part = receive(size - len(body))
                if not part:
                    return reject("version_wire_incomplete")
                body.extend(part)
            if receive(1):
                return reject("version_wire_extra_bytes")
            result = version.validate_version_reply(raw_profile, bytes(body),
                                                    http_status=200, content_type=mime)
            remaining()
        if time.monotonic() >= deadline:
            return reject("version_wire_timeout")
        return result
    except _Rejected as exc:
        return reject(str(exc))
    except TimeoutError:
        return reject("version_wire_timeout")
    except (OSError, ValueError, OverflowError):
        return reject("version_wire_io_error")
