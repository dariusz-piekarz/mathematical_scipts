"""Real TCP, synthetic Responses peers; never a model or remote provider."""
import hashlib
import json
import socket
import threading
import time
import unittest
from unittest.mock import patch

from backend import lean_local_inference_transport as wire
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_inference_protocol import encoded, response


def reply(body=None, framing='length', extra=b''):
    body = encoded(response()) if body is None else body
    head = b'HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n'
    if framing == 'length':
        return head + b'Content-Length: ' + str(len(body)).encode() + b'\r\n\r\n' + body + extra
    if framing == 'chunked':
        chunks = [body[:17], body[17:]]
        return (head + b'Transfer-Encoding: chunked\r\n\r\n'
                + b''.join(('%x\r\n' % len(part)).encode() + part + b'\r\n' for part in chunks)
                + b'0\r\n\r\n' + extra)
    return head + b'\r\n' + body


class InferenceTransportTests(unittest.TestCase):
    def exchange(self, raw_reply=None, *, split=False, hold=False, wrong_peer=False, **changes):
        raw_profile = json.loads(profile(b'weights'))
        raw_profile['limits']['max_input_bytes'] = 32768
        raw = encoded(raw_profile)
        text = 'pełne źródło twierdzenia'
        kwargs = dict(model_input=text, expected_profile_sha256=hashlib.sha256(raw).hexdigest(),
                      expected_input_sha256=hashlib.sha256(text.encode()).hexdigest())
        kwargs.update(changes)
        requests, errors = [], []
        done = threading.Event()
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen(1)
            listener.settimeout(5)
            port = listener.getsockname()[1]

            def serve():
                try:
                    with listener.accept()[0] as peer:
                        peer.settimeout(5)
                        data = bytearray()
                        while b'\r\n\r\n' not in data:
                            part = peer.recv(4096)
                            if not part:
                                requests.append(bytes(data))
                                return
                            data.extend(part)
                        head, _, body = data.partition(b'\r\n\r\n')
                        length = int(next(line.split(b':', 1)[1] for line in head.split(b'\r\n')
                                          if line.startswith(b'Content-Length:')))
                        while len(body) < length:
                            part = peer.recv(length - len(body))
                            if not part:
                                return
                            body.extend(part)
                        requests.append(bytes(head + b'\r\n\r\n' + body))
                        value = reply() if raw_reply is None else raw_reply
                        if split:
                            for byte in value:
                                peer.sendall(bytes([byte]))
                        else:
                            peer.sendall(value)
                        if hold:
                            done.wait(5)
                except (ConnectionError, TimeoutError):
                    pass
                except Exception as exc:
                    errors.append(exc)

            thread = threading.Thread(target=serve, daemon=True)
            thread.start()
            connection = socket.create_connection(('127.0.0.1', port), timeout=5)
            try:
                with patch.object(wire, '_PORT', 1 if wrong_peer else port):
                    result = wire.exchange_connected_response(raw, connection, **kwargs)
                self.assertEqual(connection.fileno(), -1)
            finally:
                connection.close()
                done.set()
                thread.join(6)
            self.assertFalse(thread.is_alive())
            self.assertFalse(errors)
        self.assertIs(result['execution_allowed'], False)
        self.assertIs(result['certificate'], False)
        return result, requests

    def test_fragmented_fixed_chunked_and_eof_framing(self):
        for framing in ('length', 'chunked', 'eof'):
            with self.subTest(framing=framing):
                result, requests = self.exchange(reply(framing=framing), split=True)
                self.assertEqual(result['status'], 'untrusted_text_received', result)
                self.assertEqual(len(requests), 1)
                head, _, body = requests[0].partition(b'\r\n\r\n')
                self.assertTrue(head.startswith(b'POST /v1/responses HTTP/1.1\r\n'))
                self.assertIn(b'Connection: close', head)
                self.assertEqual(json.loads(body)['input'], 'pełne źródło twierdzenia')
                self.assertEqual(result['request_sha256'], hashlib.sha256(requests[0]).hexdigest())

    def test_stale_pins_and_expired_deadline_send_nothing(self):
        for change in ({'expected_input_sha256': '0' * 64},
                       {'expected_profile_sha256': '0' * 64},
                       {'outer_deadline': time.monotonic() - 1},
                       {'outer_deadline': float('nan')}, {'outer_deadline': True}):
            with self.subTest(change=change):
                result, requests = self.exchange(**change)
                self.assertEqual(result['status'], 'blocked')
                self.assertFalse(result['request_send_attempted'])
                self.assertEqual(requests, [b''])

    def test_no_retry_after_reply_error_or_timeout(self):
        for value in (b'HTTP/1.1 503 Failed\r\n\r\n', reply(extra=b'x'),
                      reply(encoded({**response(), 'status': 'incomplete'}))):
            result, requests = self.exchange(value)
            self.assertEqual(result['status'], 'blocked')
            self.assertTrue(result['request_send_attempted'])
            self.assertEqual(len(requests), 1)
        result, _ = self.exchange(hold=True, outer_deadline=time.monotonic() + 0.1)
        self.assertEqual(result['error'], 'inference_wire_timeout')

    def test_ambiguous_headers_encodings_chunks_and_trailers_fail_closed(self):
        head = b'HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n'
        variants = [head + suffix for suffix in (
            b'Content-Length: 1\r\nContent-Length: 1\r\n\r\nx',
            b'Content-Length: 1\r\nTransfer-Encoding: chunked\r\n\r\nx',
            b'Content-Encoding: gzip\r\nContent-Length: 1\r\n\r\nx',
            b'Transfer-Encoding: chunked\r\n\r\n10001\r\n',
            b'Transfer-Encoding: chunked\r\n\r\n1;extension=1\r\nx\r\n0\r\n\r\n',
            b'Transfer-Encoding: chunked\r\n\r\n0\r\nUnexpected: value\r\n\r\n',
            b'Content-Length: 999999\r\n\r\n',
            b'X-Long: ' + b'x' * 4096 + b'\r\n\r\n')]
        variants.extend([reply()[:-1], reply(framing='chunked')[:-1],
                         reply().replace(b'application/json', b'text/event-stream')])
        for value in variants:
            with self.subTest(value=value[:100]):
                result, _ = self.exchange(value)
                self.assertEqual(result['status'], 'blocked', result)

    def test_total_wire_request_size_is_bounded_before_sending(self):
        text = 'x' * 32700
        result, requests = self.exchange(model_input=text,
                                         expected_input_sha256=hashlib.sha256(text.encode()).hexdigest())
        self.assertEqual(result['status'], 'blocked')
        self.assertFalse(result['request_send_attempted'])
        self.assertEqual(requests, [b''])

    def test_exact_whole_request_boundary_and_wrong_peer(self):
        text = 'x' * 30000
        result, requests = self.exchange(model_input=text,
                                         expected_input_sha256=hashlib.sha256(text.encode()).hexdigest())
        self.assertEqual(result['status'], 'untrusted_text_received', result)
        overhead = len(requests[0]) - len(text)
        text = 'x' * (32768 - overhead)
        result, requests = self.exchange(model_input=text,
                                         expected_input_sha256=hashlib.sha256(text.encode()).hexdigest())
        self.assertEqual(result['status'], 'untrusted_text_received', result)
        self.assertEqual(len(requests[0]), 32768)
        result, requests = self.exchange(model_input=text + 'x',
                                         expected_input_sha256=hashlib.sha256((text + 'x').encode()).hexdigest())
        self.assertEqual(result['error'], 'inference_wire_envelope_too_large')
        self.assertEqual(requests, [b''])
        result, requests = self.exchange(wrong_peer=True)
        self.assertEqual(result['error'], 'inference_peer_invalid')
        self.assertEqual(requests, [b''])

    def test_oversized_eof_body_and_malformed_mime_are_rejected(self):
        for value in (reply(b'x' * 65537, framing='eof'),
                      reply().replace(b'application/json', b'application/ json')):
            result, _ = self.exchange(value)
            self.assertEqual(result['status'], 'blocked', result)
