"""Real source/PID/TCP checks; isolation/store/map fixtures are synthetic.

One integration case uses real mapped files and hashes with synthetic mount flags.
No test starts a model or grants permission to run inference.
"""
from contextlib import ExitStack
import hashlib
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import threading
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from backend import lean_local_inference_observer as observer
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_inference_transport import reply


class ObserverPlatformTests(unittest.TestCase):
    def test_worker_spec_validation_and_deep_copy_without_io(self):
        spec = {'runtime_sha256': 'a' * 64, 'dependency_pins': {'/worker.so': 'b' * 64}}
        supplied = {2: spec}
        copied = observer._worker_specs(supplied, 1)
        supplied.clear()
        spec['dependency_pins'].clear()
        spec['runtime_sha256'] = 'c' * 64
        self.assertEqual(copied, {2: ('a' * 64, {'/worker.so': 'b' * 64})})
        self.assertEqual(observer._worker_specs(None, 1), {})
        for pins in ([], {True: {}}, {1: {}}, {0: {}}, {2**31: {}}, {2: None},
                     {2: {'runtime_sha256': 'a' * 64}},
                     {2: {'runtime_sha256': True, 'dependency_pins': {'/x': 'b' * 64}}},
                     {2: {'runtime_sha256': 'a' * 64, 'dependency_pins': {}}},
                     {2: {'runtime_sha256': 'a' * 64, 'dependency_pins': {'/x': 'b' * 64}, 'extra': True}},
                     {i: {} for i in range(2, observer.MAX_WORKERS + 3)}):
            with self.subTest(pins=pins):
                with self.assertRaises(observer._Blocked):
                    observer._worker_specs(pins, 1)

    def test_omitted_dependency_pins_close_socket_without_observation(self):
        connection = socket.socket()
        with patch.object(observer.identity, 'supported', return_value=True), \
             patch.object(observer.maps, 'observe_executable_maps') as inspect, \
             patch.object(observer.wire, 'exchange_connected_response') as send:
            result = observer.observe_response(
                profile(b'weights'), connection, pid=1, expected_runtime_sha256='0' * 64,
                expected_manifest_sha256='0' * 64, model_root_fd=0, models_path='/models',
                host_netns_fd=0, runtime_netns_fd=0, memory_group_path=Path('/group'),
                source_bindings=(), model_input='data', expected_profile_sha256='0' * 64,
                expected_input_sha256='0' * 64)
        self.assertEqual(result['error'], 'mapping_dependency_pins_invalid')
        self.assertEqual(connection.fileno(), -1)
        self.assertIsNone(result['output_text'])
        inspect.assert_not_called()
        send.assert_not_called()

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
                                  memory_limit_bytes=8192 * 1024**2, cpu_quota_us=400000, cpu_period_us=100000,
                                  member_pids=(os.getpid(),), member_count=1, task_limit=128, task_count=2)
        self.namespace_result = dict(status='network_namespace_snapshot_observed', network_namespace_identity=(4, 5))
        self.maps_result = dict(status='executable_maps_snapshot_observed',
                                mappings_snapshot_observed=True, snapshot_sha256='b' * 64,
                                verified_file_count=1, verified_bytes=20)

    def start_worker(self):
        worker = subprocess.Popen([sys.executable, '-I', '-c',
                                   "import sys; print('ready', flush=True); sys.stdin.buffer.read()"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        def cleanup():
            if worker.poll() is None:
                worker.kill()
            worker.communicate(timeout=5)
        self.addCleanup(cleanup)
        import select
        self.assertTrue(select.select([worker.stdout], [], [], 5)[0])
        self.assertEqual(worker.stdout.readline(), b'ready\n')
        self.memory_result.update(member_pids=tuple(sorted((os.getpid(), worker.pid))), member_count=2)
        return worker, {worker.pid: {'runtime_sha256': self.binary_pin,
                                    'dependency_pins': {'/trusted/worker.so': 'd' * 64}}}

    def exchange(self, *, mutate=None, store_hook=None, memory_hook=None, namespace_hook=None,
                 maps_hook=None, **changes):
        raw, text = profile(b'weights'), 'complete input'
        kwargs = dict(pid=os.getpid(), expected_runtime_sha256=self.binary_pin,
                      expected_manifest_sha256='a' * 64, model_root_fd=self.rootfd,
                      models_path=str(self.root), host_netns_fd=self.nsfd, runtime_netns_fd=self.nsfd,
                      memory_group_path=Path('/synthetic-cgroup'),
                      source_bindings=((self.source, self.source_pin),), model_input=text,
                      expected_profile_sha256=hashlib.sha256(raw).hexdigest(),
                      expected_input_sha256=hashlib.sha256(text.encode()).hexdigest(),
                      expected_task_limit=128,
                      dependency_pins={'/trusted/library.so': 'c' * 64})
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
            stack.enter_context(patch.object(observer.maps, 'observe_executable_maps',
                                            side_effect=maps_hook, return_value=self.maps_result))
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
        map_deadlines = []
        def maps_hook(*args, **kwargs):
            map_deadlines.append(kwargs['outer_deadline'])
            self.assertEqual(kwargs['pid'], os.getpid())
            self.assertEqual(kwargs['dependency_pins'], {'/trusted/library.so': 'c' * 64})
            return self.maps_result
        result, _, wire_deadlines = self.exchange(store_hook=store_hook, maps_hook=maps_hook,
                                                 outer_deadline=deadline)
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(seen, [deadline, deadline])
        self.assertEqual(wire_deadlines, [deadline])
        self.assertEqual(map_deadlines, [deadline, deadline])

    def test_missing_or_invalid_library_pins_never_send_http(self):
        for pins in (None, {}, [], {'/lib.so': 'bad'}, {'//lib.so': 'a' * 64},
                     {'/lib.so': True}, {None: 'a' * 64}):
            with self.subTest(pins=pins):
                result, requests, _ = self.exchange(dependency_pins=pins)
                self.assertEqual(result['error'], 'mapping_dependency_pins_invalid')
                self.assertFalse(result['exchange_attempted'])
                self.assertEqual(requests, [b''])

    def test_missing_or_invalid_task_limit_never_sends_http(self):
        for limit in (None, True, 0, -1, 4097, '128', 1.5):
            with self.subTest(limit=limit):
                result, requests, _ = self.exchange(expected_task_limit=limit)
                self.assertEqual(result['error'], 'task_limit_required')
                self.assertFalse(result['exchange_attempted'])
                self.assertEqual(requests, [b''])

    def test_incomplete_or_exceeded_task_snapshot_blocks_http(self):
        for field, value in (('task_limit', None), ('task_limit', True), ('task_limit', 129),
                             ('task_count', None), ('task_count', True), ('task_count', 0),
                             ('task_count', 129)):
            with self.subTest(field=field, value=value):
                result, requests, _ = self.exchange(memory_hook=lambda *a, **k: {
                    **self.memory_result, field: value})
                self.assertEqual(result['error'], 'task_limit_snapshot_required')
                self.assertEqual(requests, [b''])

    def test_changed_task_limit_after_http_discards_complete_text(self):
        count = 0
        def hook(*args, **kwargs):
            nonlocal count
            count += 1
            self.assertEqual(kwargs['task_limit'], 128)
            return {**self.memory_result, 'task_limit': 128 if count == 1 else 129}
        result, requests, _ = self.exchange(memory_hook=hook)
        self.assertEqual(result['error'], 'task_limit_snapshot_required')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_varying_task_count_within_cap_is_allowed(self):
        count = 0
        def hook(*args, **kwargs):
            nonlocal count
            count += 1
            return {**self.memory_result, 'task_count': 2 if count == 1 else 4}
        result, requests, _ = self.exchange(memory_hook=hook)
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(len(requests), 1)

    def test_worker_must_have_task_limit_snapshot_too(self):
        worker, pins = self.start_worker()
        def hook(pid, *args, **kwargs):
            self.assertEqual(kwargs['task_limit'], 128)
            return {**self.memory_result, 'task_limit': None if pid == worker.pid else 128}
        result, requests, _ = self.exchange(worker_pins=pins, memory_hook=hook)
        self.assertEqual(result['error'], 'task_limit_snapshot_required')
        self.assertEqual(requests, [b''])

    def test_incomplete_or_invalid_group_members_never_send_http(self):
        for members, count in ((None, 1), ([], 0), ((), 0), ((True,), 1),
                               ((0,), 1), ((2**31,), 1), ((os.getpid(),), True),
                               ((os.getpid(),), 2), ((os.getpid(), os.getpid()), 2),
                               ((os.getpid() + 1,), 1), ((os.getpid()+1, os.getpid()), 2),
                               (tuple(range(1, observer.cgroup.MAX_OBSERVED_PROCESSES + 2)),
                                observer.cgroup.MAX_OBSERVED_PROCESSES + 1)):
            with self.subTest(members=members, count=count):
                result, requests, _ = self.exchange(memory_hook=lambda *a, **k: {
                    **self.memory_result, 'member_pids': members, 'member_count': count})
                self.assertEqual(result['error'], 'group_members_snapshot_required')
                self.assertFalse(result['exchange_attempted'])
                self.assertEqual(requests, [b''])

    def test_incomplete_group_postflight_discards_complete_text(self):
        count = 0
        def hook(*args, **kwargs):
            nonlocal count
            count += 1
            return self.memory_result if count == 1 else {
                **self.memory_result, 'member_pids': None}
        result, requests, _ = self.exchange(memory_hook=hook)
        self.assertEqual(result['error'], 'group_members_snapshot_required')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_group_member_change_after_http_discards_text(self):
        count = 0
        def hook(*args, **kwargs):
            nonlocal count
            count += 1
            members = tuple(sorted((os.getpid(), os.getpid() + 1)))
            return self.memory_result if count == 1 else {
                **self.memory_result, 'member_pids': members, 'member_count': 2}
        result, requests, _ = self.exchange(memory_hook=hook)
        self.assertEqual(result['error'], 'worker_inventory_mismatch')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_real_worker_executable_and_pidfds_bracket_http(self):
        worker, pins = self.start_worker()
        deadline = time.monotonic() + 10
        calls = []
        opened = []
        actual_open = os.pidfd_open
        def open_pidfd(pid, flags=0):
            fd = actual_open(pid, flags)
            if pid == worker.pid:
                opened.append(fd)
            return fd
        def maps_hook(*args, **kwargs):
            calls.append((kwargs['pid'], kwargs['outer_deadline'], dict(kwargs['dependency_pins'])))
            return self.maps_result
        def during_exchange():
            # The first descriptor is owned by the outer observer, whereas
            # the executable checker closes its own short-lived descriptors.
            self.assertTrue(os.fstat(opened[0]).st_ino)
            self.assertFalse(observer.identity._exited(opened[0]))
        with patch.object(os, 'pidfd_open', side_effect=open_pidfd):
            result, requests, _ = self.exchange(worker_pins=pins, maps_hook=maps_hook,
                                                 outer_deadline=deadline, mutate=during_exchange)
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(len(requests), 1)
        self.assertEqual([pid for pid, _, _ in calls], [os.getpid(), worker.pid] * 2)
        self.assertEqual([limit for _, limit, _ in calls], [deadline] * 4)
        self.assertEqual([libraries for pid, _, libraries in calls if pid == worker.pid],
                         [{'/trusted/worker.so': 'd' * 64}] * 2)
        with self.assertRaises(OSError):
            os.fstat(opened[0])

    def test_unpinned_missing_and_bad_worker_block_before_http(self):
        worker, pins = self.start_worker()
        for supplied, error in ((None, 'worker_inventory_mismatch'),
                                ({}, 'worker_inventory_mismatch'),
                                ({worker.pid: {**pins[worker.pid], 'runtime_sha256': '0' * 64}},
                                 'runtime_binary_digest_mismatch'),
                                ({worker.pid: {}}, 'worker_pins_invalid')):
            with self.subTest(supplied=supplied):
                result, requests, _ = self.exchange(worker_pins=supplied)
                self.assertEqual(result['error'], error)
                self.assertFalse(result['exchange_attempted'])
                self.assertEqual(requests, [b''])
        self.memory_result.update(member_pids=(os.getpid(),), member_count=1)
        result, requests, _ = self.exchange(worker_pins=pins)
        self.assertEqual(result['error'], 'worker_inventory_mismatch')
        self.assertEqual(requests, [b''])

    def test_actual_worker_exit_during_http_discards_complete_text(self):
        worker, pins = self.start_worker()
        def terminate():
            worker.kill()
            worker.wait(timeout=5)
        result, requests, _ = self.exchange(worker_pins=pins, mutate=terminate)
        self.assertEqual(result['error'], 'worker_exited')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_worker_library_change_and_postflight_failure_discard_text(self):
        worker, pins = self.start_worker()
        for failed in (False, True):
            count = 0
            def hook(*args, **kwargs):
                nonlocal count
                if kwargs['pid'] == worker.pid:
                    count += 1
                    if count == 2:
                        return ({'status': 'blocked', 'error': 'mapping_dependency_unlisted'} if failed
                                else {**self.maps_result, 'snapshot_sha256': 'e' * 64})
                return self.maps_result
            with self.subTest(failed=failed):
                result, requests, _ = self.exchange(worker_pins=pins, maps_hook=hook)
                self.assertEqual(result['error'], 'mapping_dependency_unlisted' if failed
                                 else 'inference_snapshots_changed')
                self.assertTrue(result['exchange_attempted'])
                self.assertEqual(len(requests), 1)

    def test_worker_namespace_and_group_must_match_leader(self):
        worker, pins = self.start_worker()
        for kind in ('namespace', 'memory'):
            def namespace_hook(*args, **kwargs):
                return {**self.namespace_result, **({'network_namespace_identity': (6, 7)}
                        if kind == 'namespace' and kwargs['pid'] == worker.pid else {})}
            def memory_hook(pid, *args, **kwargs):
                return {**self.memory_result, **({'memory_group_identity': (9, 10)}
                        if kind == 'memory' and pid == worker.pid else {})}
            with self.subTest(kind=kind):
                result, requests, _ = self.exchange(worker_pins=pins, namespace_hook=namespace_hook,
                                                     memory_hook=memory_hook)
                self.assertEqual(result['error'], 'worker_context_mismatch')
                self.assertEqual(requests, [b''])

    def test_worker_pin_mutation_does_not_change_trusted_baseline(self):
        worker, pins = self.start_worker()
        observed = []
        def hook(*args, **kwargs):
            if kwargs['pid'] == worker.pid:
                observed.append(dict(kwargs['dependency_pins']))
                kwargs['dependency_pins'].clear()
            return self.maps_result
        def mutate():
            pins[worker.pid]['dependency_pins'].clear()
            pins[worker.pid]['runtime_sha256'] = '0' * 64
            pins.clear()
        result, _, _ = self.exchange(worker_pins=pins, maps_hook=hook, mutate=mutate)
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(observed, [{'/trusted/worker.so': 'd' * 64}] * 2)

    def test_worker_executable_identity_change_discards_text(self):
        worker, pins = self.start_worker()
        actual_check = observer.identity.verify_process_executable
        count = 0
        def check(*args, **kwargs):
            nonlocal count
            result = actual_check(*args, **kwargs)
            if kwargs['pid'] == worker.pid:
                count += 1
                if count == 2:
                    key = list(result['process_executable_file_identity'])
                    key[1] += 1
                    result = {**result, 'process_executable_file_identity': tuple(key)}
            return result
        with patch.object(observer.identity, 'verify_process_executable', side_effect=check):
            result, requests, _ = self.exchange(worker_pins=pins)
        self.assertEqual(result['error'], 'inference_snapshots_changed')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_incomplete_worker_executable_evidence_blocks_http(self):
        worker, pins = self.start_worker()
        actual_check = observer.identity.verify_process_executable
        for field, value in (('process_executable_snapshot_verified', False),
                             ('process_executable_sha256', None),
                             ('process_executable_bytes', True),
                             ('process_executable_file_identity', None)):
            def check(*args, **kwargs):
                result = actual_check(*args, **kwargs)
                return {**result, field: value} if kwargs['pid'] == worker.pid else result
            with self.subTest(field=field), \
                 patch.object(observer.identity, 'verify_process_executable', side_effect=check):
                result, requests, _ = self.exchange(worker_pins=pins)
                self.assertEqual(result['error'], 'worker_executable_snapshot_required')
                self.assertEqual(requests, [b''])

    def test_worker_exits_during_preflight_so_http_is_never_sent(self):
        worker, pins = self.start_worker()
        def hook(*args, **kwargs):
            worker.kill()
            worker.wait(timeout=5)
            return self.maps_result
        result, requests, _ = self.exchange(worker_pins=pins, maps_hook=hook)
        self.assertEqual(result['error'], 'worker_exited')
        self.assertFalse(result['exchange_attempted'])
        self.assertEqual(requests, [b''])

    def test_real_worker_library_hashes_with_synthetic_mount_flags(self):
        worker, pins = self.start_worker()
        def dependencies(pid):
            paths = {line.split(None, 5)[5].decode('utf-8')
                     for line in Path(f'/proc/{pid}/maps').read_bytes().splitlines()
                     if b'x' in line.split()[1] and len(line.split(None, 5)) == 6
                     and line.split(None, 5)[5].startswith(b'/')}
            result = {}
            for path in paths:
                with open(path, 'rb') as stream:
                    result[path] = hashlib.file_digest(stream, 'sha256').hexdigest()
            return result
        pins[worker.pid]['dependency_pins'] = dependencies(worker.pid)
        actual_observe = observer.maps.observe_executable_maps
        seen = []
        def hook(*args, **kwargs):
            result = actual_observe(*args, **kwargs)
            seen.append((kwargs['pid'], result))
            return result
        with patch.object(observer.maps.os, 'fstatvfs',
                          return_value=SimpleNamespace(f_flag=os.ST_RDONLY)):
            result, requests, _ = self.exchange(worker_pins=pins, maps_hook=hook,
                                                 dependency_pins=dependencies(os.getpid()))
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(len(requests), 1)
        worker_samples = [sample for pid, sample in seen if pid == worker.pid]
        self.assertEqual(len(worker_samples), 2)
        self.assertEqual(worker_samples[0]['snapshot_sha256'], worker_samples[1]['snapshot_sha256'])
        self.assertEqual(worker_samples[0]['verified_file_count'], len(pins[worker.pid]['dependency_pins']))

    def test_postflight_group_members_failure_discards_text(self):
        count = 0
        def hook(*args, **kwargs):
            nonlocal count
            count += 1
            return self.memory_result if count == 1 else {
                'status': 'blocked', 'error': 'memory_group_not_leaf'}
        result, requests, _ = self.exchange(memory_hook=hook)
        self.assertEqual(result['error'], 'memory_group_not_leaf')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)

    def test_preflight_library_failure_blocks_http(self):
        for error in ('mapping_dependency_unlisted', 'runtime_binary_digest_mismatch',
                      'mapping_mount_not_read_only', 'process_exited'):
            with self.subTest(error=error):
                result, requests, _ = self.exchange(maps_hook=lambda *a, **k: {
                    'status': 'blocked', 'error': error})
                self.assertEqual(result['error'], error)
                self.assertFalse(result['exchange_attempted'])
                self.assertEqual(requests, [b''])

    def test_postflight_library_failure_discards_complete_text(self):
        count = 0
        def hook(*args, **kwargs):
            nonlocal count
            count += 1
            return self.maps_result if count == 1 else {
                'status': 'blocked', 'error': 'mapping_dependency_unlisted'}
        result, requests, _ = self.exchange(maps_hook=hook)
        self.assertEqual(result['error'], 'mapping_dependency_unlisted')
        self.assertTrue(result['exchange_attempted'])
        self.assertEqual(len(requests), 1)
        self.assertEqual(count, 2)

    def test_changed_library_snapshot_or_coverage_discards_text(self):
        for field, value in (('snapshot_sha256', 'd' * 64), ('verified_file_count', 2),
                             ('verified_bytes', 21)):
            count = 0
            def hook(*args, **kwargs):
                nonlocal count
                count += 1
                return {**self.maps_result, **({field: value} if count == 2 else {})}
            with self.subTest(field=field):
                result, requests, _ = self.exchange(maps_hook=hook)
                self.assertEqual(result['error'], 'inference_snapshots_changed')
                self.assertTrue(result['exchange_attempted'])
                self.assertEqual(len(requests), 1)

    def test_incomplete_mapping_success_is_rejected(self):
        for field, value in (('mappings_snapshot_observed', False), ('snapshot_sha256', None),
                             ('verified_file_count', True), ('verified_bytes', 0)):
            with self.subTest(field=field):
                result, requests, _ = self.exchange(maps_hook=lambda *a, **k: {
                    **self.maps_result, field: value})
                self.assertEqual(result['error'], 'mapping_snapshot_required')
                self.assertEqual(requests, [b''])

    def test_caller_cannot_change_pins_during_exchange(self):
        pins = {'/trusted/library.so': 'c' * 64}
        observed = []
        def hook(*args, **kwargs):
            observed.append(dict(kwargs['dependency_pins']))
            # Even a checker mutating its argument must not change the baseline.
            kwargs['dependency_pins'].clear()
            return self.maps_result
        result, _, _ = self.exchange(dependency_pins=pins, maps_hook=hook,
                                     mutate=lambda: pins.clear())
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(observed, [{'/trusted/library.so': 'c' * 64}] * 2)

    def test_real_library_hashes_bracket_tcp_with_synthetic_mount_flags(self):
        paths = {line.split(None, 5)[5].decode('utf-8')
                 for line in Path('/proc/self/maps').read_bytes().splitlines()
                 if b'x' in line.split()[1] and len(line.split(None, 5)) == 6
                 and line.split(None, 5)[5].startswith(b'/')}
        pins = {}
        for path in paths:
            with open(path, 'rb') as stream:
                pins[path] = hashlib.file_digest(stream, 'sha256').hexdigest()
        real_observe = observer.maps.observe_executable_maps
        results = []
        def hook(*args, **kwargs):
            result = real_observe(*args, **kwargs)
            results.append(result)
            return result
        with patch.object(observer.maps.os, 'fstatvfs',
                          return_value=SimpleNamespace(f_flag=os.ST_RDONLY)):
            result, requests, _ = self.exchange(dependency_pins=pins, maps_hook=hook)
        self.assertEqual(result['status'], 'untrusted_text_with_snapshots', result)
        self.assertEqual(len(requests), 1)
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['snapshot_sha256'], results[1]['snapshot_sha256'])
        self.assertEqual(results[0]['verified_file_count'], len(pins))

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
