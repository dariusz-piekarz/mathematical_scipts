"""Real source/PID/TCP checks; isolation/store fixtures are explicitly synthetic."""
from contextlib import ExitStack
import hashlib
import os
from pathlib import Path
import socket
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from backend import lean_local_inference_observer as observer
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_inference_transport import reply


class ObserverPlatformTests(unittest.TestCase):
    def test_only_exact_native_observer_skips_are_classified(self):
        from scripts.atlas_ci_report import classify_skip
        name = 'tests.test_lean_local_inference_observer.NativeInferenceObserverTests.test_shared_deadline_is_not_restarted'
        reason = 'Linux inference observer requires pidfd and no-follow'
        self.assertEqual(classify_skip(name, reason), 'posix_native')
        self.assertEqual(classify_skip(name, reason + ' changed'), 'unreviewed')
        self.assertEqual(classify_skip(name.replace('NativeInferenceObserverTests', 'OtherTests'), reason), 'unreviewed')

    def test_unsupported_host_closes_socket_before_any_exchange(self):
        connection = socket.socket()
        with patch.object(observer.identity, 'supported', return_value=False), \
             patch.object(observer.wire, 'exchange_connected_response') as send:
            result = observer.observe_response(
                profile(b'weights'), connection, pid=1, expected_runtime_sha256='0' * 64,
                expected_manifest_sha256='0' * 64, model_root_fd=0, models_path='/models',
                host_netns_fd=0, runtime_netns_fd=0, memory_group_path=Path('/group'),
                source_bindings=(), model_input='data', expected_profile_sha256='0' * 64,
                expected_input_sha256='0' * 64)
        self.assertEqual(result['error'], 'process_platform_unsupported')
        self.assertEqual(connection.fileno(), -1)
        send.assert_not_called()


@unittest.skipUnless(observer.identity.supported(), 'Linux inference observer requires pidfd and no-follow')
class NativeInferenceObserverTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.source = self.root / 'source.tex'
        self.source.write_bytes(b'complete source\n')
        self.source_pin = hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.rootfd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
        self.addCleanup(os.close, self.rootfd)
        self.nsfd = os.open('/proc/self/ns/net', os.O_RDONLY | os.O_CLOEXEC)
        self.addCleanup(os.close, self.nsfd)
        with open('/proc/self/exe', 'rb') as binary:
            self.binary_pin = hashlib.file_digest(binary, 'sha256').hexdigest()
        self.store_result = dict(status='store_snapshot_verified', store_read_only_observed=True,
                                 store_launch_path_observed=True, manifest_sha256='a' * 64,
                                 verified_blob_count=3, verified_bytes=20)
        self.memory_result = dict(status='memory_group_snapshot_observed', memory_group_identity=(1, 2),
                                  memory_limit_bytes=8192 * 1024**2, cpu_quota_us=400000, cpu_period_us=100000)
        self.namespace_result = dict(status='network_namespace_snapshot_observed', network_namespace_identity=(4, 5))

    def exchange(self, *, mutate=None, store_hook=None, memory_hook=None, namespace_hook=None, **changes):
        raw, text = profile(b'weights'), 'complete input'
        kwargs = dict(pid=os.getpid(), expected_runtime_sha256=self.binary_pin,
                      expected_manifest_sha256='a' * 64, model_root_fd=self.rootfd,
                      models_path=str(self.root), host_netns_fd=self.nsfd, runtime_netns_fd=self.nsfd,
                      memory_group_path=Path('/synthetic-cgroup'),
                      source_bindings=((self.source, self.source_pin),), model_input=text,
                      expected_profile_sha256=hashlib.sha256(raw).hexdigest(),
                      expected_input_sha256=hashlib.sha256(text.encode()).hexdigest())
        kwargs.update(changes)
        requests, errors, deadlines = [], [], []
        accepted = threading.Event()
        with ExitStack() as stack:
            stack.enter_context(patch.object(observer.store, 'verify_store',
                                            side_effect=store_hook, return_value=self.store_result))
            stack.enter_context(patch.object(observer.cgroup, 'observe_process_memory_group',
                                            side_effect=memory_hook, return_value=self.memory_result))
            stack.enter_context(patch.object(observer.network, 'observe_network_namespace',
                                            side_effect=namespace_hook, return_value=self.namespace_result))
            listener = stack.enter_context(socket.socket(socket.AF_INET, socket.SOCK_STREAM))
            listener.bind(('127.0.0.1', 0))
            listener.listen(1)
            listener.settimeout(5)

            def serve():
                try:
                    with listener.accept()[0] as peer:
                        peer.settimeout(5)
                        accepted.set()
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
                        peer.sendall(reply())
                except (ConnectionError, TimeoutError):
                    pass
                except Exception as exc:
                    errors.append(exc)

            thread = threading.Thread(target=serve, daemon=True)
            thread.start()
            connection = socket.create_connection(listener.getsockname(), timeout=5)
            self.assertTrue(accepted.wait(5))
            actual_wire = observer.wire.exchange_connected_response

            def exchange_wire(*args, **kw):
                deadlines.append(kw['outer_deadline'])
                result = actual_wire(*args, **kw)
                if mutate:
                    mutate()
                return result

            try:
                with patch.object(observer.wire, '_PORT', listener.getsockname()[1]), \
                     patch.object(observer.peer.wire, '_PORT', listener.getsockname()[1]), \
                     patch.object(observer.wire, 'exchange_connected_response', side_effect=exchange_wire):
                    result = observer.observe_response(raw, connection, **kwargs)
                self.assertEqual(connection.fileno(), -1)
            finally:
                connection.close()
                thread.join(6)
            self.assertFalse(thread.is_alive())
            self.assertFalse(errors)
        self.assertIs(result['execution_allowed'], False)
        self.assertIs(result['certificate'], False)
        self.assertIs(result['peer_process_bound'], False)
        self.assertTrue(os.fstat(self.rootfd).st_ino)
        self.assertTrue(os.fstat(self.nsfd).st_ino)
        if result['status'] == 'blocked':
            self.assertIsNone(result['output_text'])
            self.assertIs(result['snapshots_match'], False)
        return result, requests, deadlines

    def test_real_process_source_and_tcp_with_synthetic_isolation(self):
        result, requests, _ = self.exchange()
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertTrue(result['snapshots_match'])
        self.assertGreater(result['peer_socket_inode'], 0)
        self.assertEqual(len(requests), 1)
        self.assertTrue(result['output_text'])
        self.assertTrue(os.fstat(self.rootfd).st_ino)
        self.assertTrue(os.fstat(self.nsfd).st_ino)

    def test_source_change_after_response_suppresses_text(self):
        result, requests, _ = self.exchange(mutate=lambda: self.source.write_bytes(b'changed\n'))
        self.assertEqual(result['error'], 'source_digest_changed')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_same_bytes_replaced_inode_is_rejected(self):
        def replace():
            raw = self.source.read_bytes()
            self.source.rename(self.root / 'old.tex')
            self.source.write_bytes(raw)
        result, _, _ = self.exchange(mutate=replace)
        self.assertEqual(result['error'], 'inference_snapshots_changed')

    def test_source_change_during_preflight_sends_nothing(self):
        def store_hook(*args, **kwargs):
            self.source.write_bytes(b'changed during store hashing')
            return self.store_result
        result, requests, _ = self.exchange(store_hook=store_hook)
        self.assertEqual(result['error'], 'source_digest_changed')
        self.assertFalse(result['exchange_attempted'])
        self.assertEqual(requests, [b''])

    def test_mandatory_checks_fail_before_sending(self):
        for field in ('store_read_only_observed', 'store_launch_path_observed'):
            self.store_result[field] = False
            result, requests, _ = self.exchange()
            self.assertEqual(result['error'], 'store_binding_required')
            self.assertEqual(requests, [b''])
            self.store_result[field] = True
        for changes in ({'expected_runtime_sha256': '0' * 64}, {'expected_input_sha256': '0' * 64},
                        {'source_bindings': ()}, {'model_root_fd': -1},
                        {'outer_deadline': time.monotonic() - 1}):
            result, requests, _ = self.exchange(**changes)
            self.assertEqual(result['status'], 'blocked')
            self.assertEqual(requests, [b''])

    def test_changed_limits_or_namespace_after_response_suppress_text(self):
        for kind in ('memory', 'namespace'):
            count = 0
            def hook(*args, **kwargs):
                nonlocal count
                count += 1
                value = dict(self.memory_result if kind == 'memory' else self.namespace_result)
                if count == 2:
                    value['cpu_quota_us' if kind == 'memory' else 'network_namespace_identity'] = 999
                return value
            result, _, _ = self.exchange(**{kind + '_hook': hook})
            self.assertEqual(result['error'], 'inference_snapshots_changed')

    def test_source_symlink_and_linked_parent_are_rejected(self):
        link = self.root / 'source-link.tex'
        link.symlink_to(self.source)
        result, requests, _ = self.exchange(source_bindings=((link, self.source_pin),))
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(requests, [b''])
        directory = self.root / 'linked'
        directory.symlink_to(self.root, target_is_directory=True)
        result, requests, _ = self.exchange(source_bindings=((directory / 'source.tex', self.source_pin),))
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(requests, [b''])

    def test_shared_deadline_is_not_restarted(self):
        deadline = time.monotonic() + 10
        seen = []
        def store_hook(*args, **kwargs):
            seen.append(kwargs['outer_deadline'])
            return self.store_result
        result, _, wire_deadlines = self.exchange(store_hook=store_hook, outer_deadline=deadline)
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(seen, [deadline, deadline])
        self.assertEqual(wire_deadlines, [deadline])

    def test_post_store_failure_suppresses_complete_response(self):
        count = 0
        def hook(*args, **kwargs):
            nonlocal count
            count += 1
            self.assertIs(kwargs['require_read_only'], True)
            return self.store_result if count == 1 else {'status': 'blocked', 'error': 'store_blob_changed'}
        result, requests, _ = self.exchange(store_hook=hook)
        self.assertEqual(result['error'], 'store_blob_changed')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_wrong_tcp_owner_blocks_before_send(self):
        with patch.object(observer.peer, 'observe_tcp_peer',
                          return_value={'status': 'blocked', 'error': 'peer_descriptor_not_found'}):
            result, requests, _ = self.exchange()
        self.assertEqual(result['error'], 'peer_descriptor_not_found')
        self.assertEqual(requests, [b''])

    def test_observed_exit_after_http_suppresses_complete_response(self):
        exited = [False]
        with patch.object(observer.identity, '_exited', side_effect=lambda fd: exited[0]):
            result, requests, _ = self.exchange(mutate=lambda: exited.__setitem__(0, True))
        self.assertEqual(result['error'], 'process_exited')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_oversized_and_hardlinked_sources_block_before_send(self):
        with patch.object(observer, 'MAX_SOURCE_BYTES', 5):
            result, requests, _ = self.exchange()
        self.assertEqual(result['error'], 'source_file_invalid')
        self.assertEqual(requests, [b''])
        os.link(self.source, self.root / 'second-link.tex')
        result, requests, _ = self.exchange()
        self.assertEqual(result['error'], 'source_file_invalid')
        self.assertEqual(requests, [b''])
