"""Prepared-controller refusals and cleanup; native full exec is in CI fixture."""
import copy
import hashlib
import json
import os
from pathlib import Path
import socket
import tempfile
import time
import unittest
from unittest.mock import patch

from backend import lean_local_launcher as launcher
from tests.test_lean_local_artifact import profile

REASON = 'Linux prepared launcher requires fork, pidfd and no-follow'


def description():
    raw = profile(b'weights')
    value = dict(schema_version=1, profile_sha256=hashlib.sha256(raw).hexdigest(),
        runtime_sha256='a'*64, manifest_sha256='b'*64,
        executable='/opt/fixture/bin', models='/var/fixture/models', private_home='/tmp/fixture-home',
        input='complete source', input_sha256=hashlib.sha256(b'complete source').hexdigest(),
        source_bindings=[['/opt/fixture/source.txt', 'c'*64]],
        dependency_pins={'/opt/fixture/bin': 'a'*64}, task_limit=8, deadline=time.monotonic()+20,
        service={'path': '/sys/fs/cgroup/system.slice/atlas-lean-runtime-test.service', 'identity': [1, 2]})
    return raw, value


def encode(value):
    payload = json.dumps(value).encode('utf-8')
    return payload, hashlib.sha256(payload).hexdigest()


class PreparedLauncherTests(unittest.TestCase):
    def setUp(self):
        self.raw, self.value = description()

    def check(self, value=None):
        return launcher._prepare(self.raw, *encode(self.value if value is None else value))

    def test_exact_preparation_and_copied_observation_inputs(self):
        parsed, limits = self.check()
        self.assertEqual(parsed['source_bindings'], ((Path('/opt/fixture/source.txt'), 'c'*64),))
        self.assertEqual(limits['ram_mib'], 8192)
        self.assertEqual(parsed['dependency_pins'], self.value['dependency_pins'])
        parsed['dependency_pins'].clear()
        self.assertTrue(self.value['dependency_pins'])

    def test_changed_prepared_bytes_are_rejected_before_decode(self):
        payload, pin = encode(self.value)
        for data, expected in ((payload+b' ', pin), (payload, '0'*64), (b'not-json', pin)):
            with self.subTest(data=data[:12]), self.assertRaisesRegex(launcher._Blocked, 'prepared_digest'):
                launcher._prepare(self.raw, data, expected)

    def test_envelope_limit_and_exact_byte_type(self):
        for payload in (b'', b'x'*(launcher.MAX_PREPARED_BYTES+1), bytearray(b'{}')):
            with self.subTest(kind=type(payload)), self.assertRaises(launcher._Blocked):
                launcher._prepare(self.raw, payload, 'a'*64)

    def test_no_extra_command_or_callback_or_worker_fields(self):
        for key in ('argv', 'shell', 'callback', 'worker_pins', 'env'):
            value = copy.deepcopy(self.value); value[key] = 'forbidden'
            with self.subTest(key=key), self.assertRaisesRegex(launcher._Blocked, 'prepared_invalid'):
                self.check(value)

    def test_exact_schema_version_and_required_fields(self):
        for version in (True, '1', 0, 2):
            value = copy.deepcopy(self.value); value['schema_version'] = version
            with self.subTest(version=version), self.assertRaises(launcher._Blocked):
                self.check(value)
        for key in self.value:
            value = copy.deepcopy(self.value); del value[key]
            with self.subTest(missing=key), self.assertRaises(launcher._Blocked):
                self.check(value)

    def test_profile_and_input_pins_are_checked_before_launch(self):
        for key in ('profile_sha256', 'input_sha256'):
            value = copy.deepcopy(self.value); value[key] = '0'*64
            with self.subTest(key=key), self.assertRaises((launcher._Blocked, ValueError)):
                self.check(value)

    def test_binary_and_manifest_pins_are_required(self):
        for key in ('runtime_sha256', 'manifest_sha256'):
            value = copy.deepcopy(self.value); value[key] = 'missing'
            with self.subTest(key=key), self.assertRaisesRegex(launcher._Blocked, 'pin_required'):
                self.check(value)

    def test_paths_cannot_overlap_or_traverse(self):
        for key, path in (('executable', '../bin'), ('models', '/tmp/fixture-home/models'),
                          ('private_home', '/var/fixture/models/home'), ('executable', '/opt/../bin')):
            value = copy.deepcopy(self.value); value[key] = path
            with self.subTest(key=key, path=path), self.assertRaisesRegex(launcher._Blocked, 'paths_invalid'):
                self.check(value)

    def test_sources_are_complete_canonical_unique_and_pinned(self):
        for sources in ([], [['relative', 'c'*64]], [['/a', 'bad']], [['/a', 'c'*64, 'extra']],
                        [['/a', 'c'*64], ['/a', 'c'*64]], {'/a': 'c'*64}):
            value = copy.deepcopy(self.value); value['source_bindings'] = sources
            with self.subTest(sources=sources), self.assertRaises(launcher._Blocked):
                self.check(value)

    def test_task_limit_type_and_bounds(self):
        for cap in (True, 0, 4097, '8', None):
            value = copy.deepcopy(self.value); value['task_limit'] = cap
            with self.subTest(cap=cap), self.assertRaisesRegex(launcher._Blocked, 'task_limit_invalid'):
                self.check(value)

    def test_deadlines_reject_boolean_nonfinite_and_nonpositive(self):
        for deadline in (True, 0, -1, float('inf'), float('nan'), '20'):
            value = copy.deepcopy(self.value); value['deadline'] = deadline
            with self.subTest(deadline=deadline), self.assertRaises((ValueError, launcher._Blocked)):
                self.check(value)

    def test_service_identity_and_structure_are_required(self):
        for service in (None, {}, {'path': '/a', 'identity': [True, 2]},
                        {'path': '/a/../b', 'identity': [1, 2]},
                        {'path': '/a', 'identity': [1, 2], 'approved': True}):
            value = copy.deepcopy(self.value); value['service'] = service
            with self.subTest(service=service), self.assertRaises(launcher._Blocked):
                self.check(value)

    def test_duplicate_keys_and_deep_json_are_refused(self):
        for payload in (b'{"schema_version":1,"schema_version":1}', b'['*17+b'0'+b']'*17):
            with self.subTest(payload=payload[:20]), self.assertRaises(ValueError):
                launcher._prepare(self.raw, payload, hashlib.sha256(payload).hexdigest())

    def test_platform_refusal_preserves_borrowed_descriptor(self):
        payload, pin = encode(self.value)
        with tempfile.TemporaryFile() as stream, patch.object(launcher.supervisor, 'supported', return_value=False), \
             patch.object(launcher.cgroup.ProcessGroup, 'create') as create:
            result = launcher.run_prepared(self.raw, payload,
                expected_prepared_sha256=pin, model_root_fd=stream.fileno(),
                host_netns_fd=stream.fileno(), runtime_netns_fd=stream.fileno())
            self.assertEqual(result['error'], 'launcher_platform_unsupported')
            self.assertIsNone(result['output_text'])
            self.assertFalse(result['child_spawned'])
            self.assertFalse(result['execution_allowed'])
            self.assertFalse(result['certificate'])
            os.fstat(stream.fileno())
            create.assert_not_called()

    def test_skip_classification_is_exact(self):
        from scripts.atlas_ci_report import classify_skip
        name = 'tests.test_lean_local_launcher.NativePreparedLauncherTests.test_service_membership'
        self.assertEqual(classify_skip(name, REASON), 'posix_native')
        self.assertEqual(classify_skip(name, REASON+' changed'), 'unreviewed')
        self.assertEqual(classify_skip(name.replace('lean_local_launcher', 'other'), REASON), 'unreviewed')


@unittest.skipUnless(launcher.supervisor.supported(), REASON)
class NativePreparedLauncherTests(unittest.TestCase):
    def test_refusal_pipe_is_bounded_and_drained_before_any_connection(self):
        for message in (b'runtime_binary_digest_mismatch', b'bad message', b'x'*1025):
            incoming, outgoing = os.pipe2(os.O_CLOEXEC | os.O_NONBLOCK)
            handle = os.pidfd_open(os.getpid(), 0)
            try:
                os.write(outgoing, message); os.close(outgoing)
                with patch.object(launcher.socket, 'socket') as connect, self.assertRaises(launcher._Blocked):
                    launcher._connect(handle, incoming, time.monotonic()+1)
                connect.assert_not_called()
            finally:
                os.close(incoming); os.close(handle)

    def test_startup_pipe_stall_obeys_original_deadline(self):
        incoming, outgoing = os.pipe2(os.O_CLOEXEC | os.O_NONBLOCK)
        handle = os.pidfd_open(os.getpid(), 0)
        try:
            started = time.monotonic()
            with self.assertRaisesRegex(launcher._Blocked, 'launcher_deadline_exceeded'):
                launcher._connect(handle, incoming, started+.05)
            self.assertLess(time.monotonic()-started, 1)
        finally:
            for fd in (incoming, outgoing, handle): os.close(fd)

    def test_service_membership_and_replacement_are_checked(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name).resolve()
            service = root / 'system.slice/atlas-lean-runtime-test.service'
            service.mkdir(parents=True)
            info = service.stat()
            value = {'service': {'path': str(service), 'identity': [info.st_dev, info.st_ino]}}
            member = b'0::/system.slice/atlas-lean-runtime-test.service/client\n'
            with patch.object(launcher.cgroup, 'CGROUP_MOUNT', root), \
                 patch.object(launcher.cgroup, '_delegated_parent', return_value=service), \
                 patch.object(launcher.supervisor, '_read', return_value=member):
                launcher._service(value)
                value['service']['identity'][1] += 1
                with self.assertRaisesRegex(launcher._Blocked, 'service_replaced'):
                    launcher._service(value)
                value['service']['identity'][1] -= 1
                with patch.object(launcher.supervisor, '_read', return_value=b'0::/outside\n'), \
                     self.assertRaisesRegex(launcher._Blocked, 'membership_mismatch'):
                    launcher._service(value)
                with patch.object(launcher.cgroup, '_delegated_parent', return_value=root), \
                     self.assertRaisesRegex(launcher._Blocked, 'delegation_mismatch'):
                    launcher._service(value)

    def test_expired_preparation_stops_before_group_or_fork(self):
        raw, value = description(); value['deadline'] = time.monotonic()-1
        payload, pin = encode(value)
        with patch.object(launcher.binary, '_exec_identity_safe', return_value=True), \
             patch.object(launcher.os, 'getuid', return_value=1000), \
             patch.object(launcher.cgroup.ProcessGroup, 'create') as create, \
             patch.object(launcher, '_service') as service, patch.object(launcher.os, 'fork') as fork:
            result = launcher.run_prepared(raw, payload, expected_prepared_sha256=pin,
                                           model_root_fd=4, host_netns_fd=5, runtime_netns_fd=6)
            self.assertEqual(result['error'], 'launcher_deadline_exceeded')
            create.assert_not_called(); service.assert_not_called(); fork.assert_not_called()

    def test_failed_pidfd_still_cleans_and_reaps_own_child(self):
        raw, value = description(); payload, pin = encode(value)
        with tempfile.TemporaryFile() as fd, \
             patch.object(launcher.binary, '_exec_identity_safe', return_value=True), \
             patch.object(launcher.os, 'getuid', return_value=1000), patch.object(launcher, '_service'), \
             patch.object(launcher.cgroup.ProcessGroup, 'create', return_value=object()), \
             patch.object(launcher.supervisor, '_group_key', return_value=(1, 2)), \
             patch.object(launcher.os, 'fork', return_value=12345), \
             patch.object(launcher.os, 'pidfd_open', side_effect=OSError('no handles')), \
             patch.object(launcher.supervisor, '_phase', return_value={'removed': True}), \
             patch.object(launcher.supervisor, '_stop_and_reap', return_value=-9) as reap:
            result = launcher.run_prepared(raw, payload, expected_prepared_sha256=pin,
                model_root_fd=fd.fileno(), host_netns_fd=fd.fileno(), runtime_netns_fd=fd.fileno())
            self.assertTrue(result['child_spawned'])
            self.assertTrue(result['runtime_reaped'])
            self.assertEqual(result['launcher_cleanup_status'], 'group_removed')
            self.assertIsNone(result['output_text'])
            reap.assert_called_once_with(12345, None)
            os.fstat(fd.fileno())

    def test_reap_failure_withdraws_previously_observed_text(self):
        raw, value = description(); payload, pin = encode(value)
        connection = socket.socket()
        positive = {'status': 'untrusted_text_after_cleanup', 'output_text': 'untrusted draft',
                    'runtime_group_removed': True, 'execution_allowed': False, 'certificate': False,
                    'error': None}
        def observe(*args, **kwargs):
            connection.close()
            return positive
        with tempfile.TemporaryFile() as fd, \
             patch.object(launcher.binary, '_exec_identity_safe', return_value=True), \
             patch.object(launcher.os, 'getuid', return_value=1000), patch.object(launcher, '_service'), \
             patch.object(launcher.cgroup.ProcessGroup, 'create', return_value=object()), \
             patch.object(launcher.supervisor, '_group_key', return_value=(1, 2)), \
             patch.object(launcher.os, 'fork', return_value=12345), \
             patch.object(launcher.os, 'pidfd_open', side_effect=lambda *a: os.dup(fd.fileno())), \
             patch.object(launcher, '_connect', return_value=connection), \
             patch.object(launcher.supervisor, 'supervise_response', side_effect=observe), \
             patch.object(launcher.supervisor, '_stop_and_reap', side_effect=launcher.supervisor._Blocked('reap failed')):
            result = launcher.run_prepared(raw, payload, expected_prepared_sha256=pin,
                model_root_fd=fd.fileno(), host_netns_fd=fd.fileno(), runtime_netns_fd=fd.fileno())
        self.assertEqual(result['error'], 'launcher_reap_unconfirmed')
        self.assertIsNone(result['output_text'])
        self.assertEqual(result['status'], 'blocked')
        self.assertFalse(result['certificate'])

    def test_unknown_group_identity_never_invokes_kill(self):
        raw, value = description(); payload, pin = encode(value)
        with tempfile.TemporaryFile() as fd, \
             patch.object(launcher.binary, '_exec_identity_safe', return_value=True), \
             patch.object(launcher.os, 'getuid', return_value=1000), patch.object(launcher, '_service'), \
             patch.object(launcher.cgroup.ProcessGroup, 'create', return_value=object()), \
             patch.object(launcher.supervisor, '_group_key', side_effect=launcher.supervisor._Blocked('no key')), \
             patch.object(launcher.supervisor, '_phase', side_effect=lambda action, *a: action()), \
             patch.object(launcher.os, 'fork') as fork:
            result = launcher.run_prepared(raw, payload, expected_prepared_sha256=pin,
                model_root_fd=fd.fileno(), host_netns_fd=fd.fileno(), runtime_netns_fd=fd.fileno())
        fork.assert_not_called()
        self.assertEqual(result['error'], 'launcher_cleanup_unconfirmed')
        self.assertIsNone(result['output_text'])
