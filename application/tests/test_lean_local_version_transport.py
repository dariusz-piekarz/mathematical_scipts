"""Real loopback socket fixtures, not a supervised Ollama runtime."""
import socket
import threading
import time
import unittest
from unittest.mock import patch

from backend import lean_local_version_transport as wire
from tests.test_lean_local_artifact import profile

_BODY = b'{"version":"0.1.2"}'


def reply(body=_BODY, *, status=b"200 OK", headers=None):
    if headers is None:
        headers = (b"Content-Type: application/json\r\nContent-Length: "
                   + str(len(body)).encode() + b"\r\n")
    return b"HTTP/1.1 " + status + b"\r\n" + headers + b"\r\n" + body


class RuntimeVersionTransportTests(unittest.TestCase):
    def exchange(self, parts, *, raw=None, hold=False, wrong_port=False,
                 outer_deadline=None):
        if raw is None:
            raw = profile(b"weights")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen(1)
            listener.settimeout(5)
            port = listener.getsockname()[1]
            requests = []
            errors = []
            done = threading.Event()

            def serve():
                try:
                    with listener.accept()[0] as peer:
                        peer.settimeout(5)
                        request = bytearray()
                        while b"\r\n\r\n" not in request:
                            chunk = peer.recv(1024)
                            if not chunk:
                                break
                            request.extend(chunk)
                        requests.append(bytes(request))
                        if request:
                            for part in parts:
                                peer.sendall(part)
                            if hold:
                                done.wait(5)
                except (ConnectionError, TimeoutError):
                    # Negative fixtures may intentionally close early.
                    pass
                except Exception as exc:
                    errors.append(exc)

            thread = threading.Thread(target=serve, daemon=True)
            thread.start()
            connection = socket.create_connection(("127.0.0.1", port), timeout=5)
            try:
                with patch.object(wire, "_PORT", port if not wrong_port else 1):
                    result = wire.read_connected_version(raw, connection,
                                                         outer_deadline=outer_deadline)
                self.assertEqual(connection.fileno(), -1)
            finally:
                connection.close()
                done.set()
                thread.join(6)
            self.assertFalse(thread.is_alive())
            self.assertFalse(errors)
        for flag in ("runtime_verified", "runtime_version_verified", "model_verified",
                     "license_verified", "limits_enforced", "offline_verified",
                     "transport_available", "available", "model_called",
                     "automatic_fallback", "external_transfer_allowed",
                     "execution_allowed", "certificate"):
            self.assertIs(result[flag], False, flag)
        return result, requests

    def test_fragmented_reply_and_fixed_request(self):
        data = reply()
        result, requests = self.exchange([data[:12], data[12:35], data[35:-2], data[-2:]])
        self.assertEqual(requests, [wire._REQUEST])
        self.assertEqual(result["status"], "version_reply_matches_profile")
        self.assertEqual(result["reported_version"], "0.1.2")

    def test_reject_redirect_and_mismatch(self):
        self.assertEqual(self.exchange([reply(status=b"302 Found")])[0]["error"],
                         "version_http_status_invalid")
        self.assertEqual(self.exchange([reply(b'{"version":"0.1.3"}')])[0]["error"],
                         "reported_version_mismatch")

    def test_reject_ambiguous_and_unsupported_framing(self):
        for headers, error in (
            (b"Content-Length: 19\r\ncontent-length: 19\r\n", "version_wire_header_invalid"),
            (b"Transfer-Encoding: chunked\r\nContent-Length: 19\r\n", "version_wire_encoding_unsupported"),
            (b"Content-Encoding: gzip\r\nContent-Length: 19\r\n", "version_wire_encoding_unsupported"),
            (b"Content-Length: 1025\r\n", "version_wire_length_invalid"),
            (b"Content-Length: +19\r\n", "version_wire_length_invalid"),
            (b"Content-Type: application/json\r\n", "version_wire_length_invalid"),
        ):
            with self.subTest(headers=headers):
                self.assertEqual(self.exchange([reply(headers=headers)])[0]["error"], error)

    def test_reject_truncated_and_extra_body(self):
        self.assertEqual(self.exchange([reply()[:-1]])[0]["error"], "version_wire_incomplete")
        self.assertEqual(self.exchange([reply() + b"x"])[0]["error"], "version_wire_extra_bytes")

    def test_header_bound(self):
        data = b"HTTP/1.1 200 OK\r\nX: " + b"a" * wire.MAX_HEADER_BYTES
        self.assertEqual(self.exchange([data])[0]["error"], "version_wire_header_too_large")

    def test_invalid_profile_and_wrong_peer_send_nothing(self):
        for kwargs, error in (({"raw": b"{}"}, "profile_invalid"),
                              ({"wrong_port": True}, "version_wire_peer_invalid")):
            result, requests = self.exchange([], **kwargs)
            self.assertEqual(result["error"], error)
            self.assertEqual(requests, [b""])

    def test_deadline_includes_waiting_for_eof(self):
        import json
        data = json.loads(profile(b"weights"))
        data["limits"]["timeout_seconds"] = 1
        self.assertEqual(self.exchange([reply()], raw=json.dumps(data).encode(), hold=True)[0]["error"],
                         "version_wire_timeout")

    def test_outer_deadline_invalid_or_expired_sends_nothing(self):
        for value in (True, "100", float("nan"), float("inf"),
                      float("-inf"), 10**400):
            with self.subTest(value=value):
                result, requests = self.exchange([], outer_deadline=value)
                self.assertEqual(result["error"], "invalid_deadline")
                self.assertEqual(requests, [b""])
        result, requests = self.exchange([], outer_deadline=time.monotonic() - 1)
        self.assertEqual(result["error"], "version_wire_timeout")
        self.assertEqual(requests, [b""])

    def test_outer_deadline_can_shorten_but_not_extend_profile(self):
        import json
        data = json.loads(profile(b"weights"))
        data["limits"]["timeout_seconds"] = 1
        raw = json.dumps(data).encode()
        # A long supervisor budget may not extend the one-second profile.
        result, _ = self.exchange([reply()], raw=raw, hold=True,
                                  outer_deadline=time.monotonic() + 60)
        self.assertEqual(result["error"], "version_wire_timeout")
        # A short supervisor budget is honored even with a long profile.
        data["limits"]["timeout_seconds"] = 600
        raw = json.dumps(data).encode()
        result, _ = self.exchange([reply()], raw=raw, hold=True,
                                  outer_deadline=time.monotonic() + 1)
        self.assertEqual(result["error"], "version_wire_timeout")

    def test_exact_wire_bounds(self):
        body = _BODY + b" " * (wire.version.MAX_REPLY_BYTES - len(_BODY))
        headers = (b"Content-Type: application/json\r\nContent-Length: "
                   + str(len(body)).encode() + b"\r\nX-Pad: ")
        empty = reply(b"", headers=headers + b"\r\n")
        padding = wire.MAX_HEADER_BYTES - len(empty)
        self.assertGreater(padding, 0)
        data = reply(body, headers=headers + b"x" * padding + b"\r\n")
        self.assertEqual(len(data) - len(body), wire.MAX_HEADER_BYTES)
        self.assertEqual(self.exchange([data])[0]["status"],
                         "version_reply_matches_profile")
        bigger = reply(body, headers=headers + b"x" * (padding + 1) + b"\r\n")
        self.assertEqual(self.exchange([bigger])[0]["error"],
                         "version_wire_header_too_large")
