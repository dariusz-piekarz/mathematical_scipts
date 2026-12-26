"""Internal wire primitive for an already authorized, isolated supervisor.

No connect/DNS/proxy, process launch, retries or application integration.
The trusted caller must validate current sources and bind the fresh socket
to the pinned runtime/model and isolation before calling, then recheck them
afterward. A successful exchange does not attest those conditions. The
application adapter remains blocked pending integration and security review.
"""
from __future__ import annotations

import hashlib
import math
import re
import socket
import time

from backend import lean_local_inference_protocol as protocol
from backend import lean_local_runtime as runtime
from backend.lean_local_version_transport import _FIELD, _STATUS

_PORT = 11434
MAX_HEADER_BYTES = 4096
MAX_WIRE_BYTES = 131072


def exchange_connected_response(raw_profile: bytes, connection: socket.socket, *,
                                model_input: str, expected_profile_sha256: str,
                                expected_input_sha256: str,
                                outer_deadline: float | None = None) -> dict:
    """Consume/close one exclusive socket; bounded send, framing, body and EOF.

    This function actually sends POST when explicitly called by the trusted
    supervisor. Unit tests use synthetic peers. No GUI or adapter calls it.
    The deadline is cooperative; the outer supervisor must enforce hard
    termination and resource limits. Reported token usage is untrusted data.
    """
    base = {'status': 'blocked', 'request_send_attempted': False, 'output_text': None,
            'execution_allowed': False, 'certificate': False}
    if type(connection) is not socket.socket:
        return {**base, 'error': 'inference_socket_required'}
    started = time.monotonic()
    try:
        with connection:
            body = protocol.prepare_body(
                raw_profile, model_input, expected_profile_sha256=expected_profile_sha256,
                expected_input_sha256=expected_input_sha256)
            profile = runtime.validate_profile(raw_profile)['profile']
            request = (b'POST /v1/responses HTTP/1.1\r\nHost: 127.0.0.1:11434\r\n'
                       b'Content-Type: application/json\r\nAccept: application/json\r\n'
                       b'Connection: close\r\nContent-Length: ' + str(len(body)).encode('ascii')
                       + b'\r\n\r\n' + body)
            if len(request) > profile['limits']['max_input_bytes']:
                raise ValueError('inference_wire_envelope_too_large')
            deadline = started + profile['limits']['timeout_seconds']
            if outer_deadline is not None:
                if (type(outer_deadline) not in (int, float)
                        or not math.isfinite(outer_deadline)):
                    raise ValueError('inference_deadline_invalid')
                deadline = min(deadline, outer_deadline)

            def remaining():
                budget = deadline - time.monotonic()
                if budget <= 0:
                    raise TimeoutError
                return budget

            remaining()
            if (connection.family != socket.AF_INET
                    or connection.getsockopt(socket.SOL_SOCKET, socket.SO_TYPE) != socket.SOCK_STREAM
                    or connection.getsockname()[0] != '127.0.0.1'
                    or connection.getpeername() != ('127.0.0.1', _PORT)):
                raise ValueError('inference_peer_invalid')
            connection.settimeout(remaining())
            # A failed send can still have transmitted part of a request.
            base['request_send_attempted'] = True
            connection.sendall(request)
            remaining()
            pending = bytearray()
            received = 0

            def receive(count):
                nonlocal received
                connection.settimeout(remaining())
                part = connection.recv(count)
                received += len(part)
                remaining()
                if received > MAX_WIRE_BYTES:
                    raise ValueError('inference_wire_too_large')
                return part

            def exact(count):
                while len(pending) < count:
                    part = receive(min(4096, count - len(pending)))
                    if not part:
                        raise ValueError('inference_reply_incomplete')
                    pending.extend(part)
                value = bytes(pending[:count])
                del pending[:count]
                return value

            def line(limit):
                while b'\r\n' not in pending:
                    if len(pending) >= limit:
                        raise ValueError('inference_line_too_large')
                    part = receive(1)
                    if not part:
                        raise ValueError('inference_reply_incomplete')
                    pending.extend(part)
                index = pending.index(b'\r\n')
                if index + 2 > limit:
                    raise ValueError('inference_line_too_large')
                return exact(index + 2)[:-2]

            while b'\r\n\r\n' not in pending:
                if len(pending) >= MAX_HEADER_BYTES:
                    raise ValueError('inference_header_too_large')
                part = receive(min(1024, MAX_HEADER_BYTES - len(pending)))
                if not part:
                    raise ValueError('inference_reply_incomplete')
                pending.extend(part)
            header, _, tail = pending.partition(b'\r\n\r\n')
            pending[:] = tail
            lines = bytes(header).split(b'\r\n')
            match = _STATUS.fullmatch(lines[0])
            if not match or match[1] != b'200':
                raise ValueError('inference_http_status_invalid')
            fields = {}
            for entry in lines[1:]:
                name, separator, value = entry.partition(b':')
                name = name.lower()
                if (not separator or not _FIELD.fullmatch(name) or name in fields
                        or any(byte < 32 or byte > 126 for byte in value)):
                    raise ValueError('inference_header_invalid')
                fields[name] = value.strip()
            mime = fields.get(b'content-type', b'').lower()
            if not re.fullmatch(rb'application/json(?: *; *charset=utf-8)?', mime):
                raise ValueError('inference_content_type_invalid')
            length = fields.get(b'content-length')
            transfer = fields.get(b'transfer-encoding')
            if b'content-encoding' in fields or (length is not None and transfer is not None):
                raise ValueError('inference_framing_invalid')
            if transfer is not None:
                if transfer.lower() != b'chunked':
                    raise ValueError('inference_encoding_unsupported')
                chunks = bytearray()
                for _ in range(4096):
                    size_text = line(32)
                    if not re.fullmatch(rb'[0-9a-fA-F]{1,8}', size_text):
                        raise ValueError('inference_chunk_invalid')
                    size = int(size_text, 16)
                    if len(chunks) + size > protocol.MAX_REPLY_BYTES:
                        raise ValueError('inference_reply_size_invalid')
                    if not size:
                        if exact(2) != b'\r\n':
                            raise ValueError('inference_trailers_forbidden')
                        break
                    chunks.extend(exact(size))
                    if exact(2) != b'\r\n':
                        raise ValueError('inference_chunk_invalid')
                else:
                    raise ValueError('inference_chunk_count_exceeded')
                reply = bytes(chunks)
            elif length is not None:
                if (not re.fullmatch(rb'[1-9][0-9]{0,5}', length)
                        or int(length) > protocol.MAX_REPLY_BYTES):
                    raise ValueError('inference_reply_size_invalid')
                reply = exact(int(length))
            else:
                while True:
                    part = receive(min(4096, protocol.MAX_REPLY_BYTES + 1 - len(pending)))
                    if not part:
                        break
                    pending.extend(part)
                    if len(pending) > protocol.MAX_REPLY_BYTES:
                        raise ValueError('inference_reply_size_invalid')
                reply = bytes(pending)
                pending.clear()
            if pending or receive(1):
                raise ValueError('inference_reply_extra_bytes')
            result = protocol.validate_reply(raw_profile, reply)
            remaining()
        remaining()
        return {**base, **result, 'request_sha256': hashlib.sha256(request).hexdigest(),
                'error': None}
    except TimeoutError:
        return {**base, 'error': 'inference_wire_timeout'}
    except (ValueError, OverflowError) as exc:
        return {**base, 'error': str(exc) if isinstance(exc, ValueError)
                else 'inference_deadline_invalid'}
    except OSError:
        return {**base, 'error': 'inference_wire_io_error'}
