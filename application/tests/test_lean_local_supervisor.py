"""Real fork/pipe supervision; synthetic observation unless explicitly stated.

The delegated test kills a real runtime fixture and descendant in cgroup v2.
No test starts a model or authorizes inference.
"""
import hashlib
import json
import os
from pathlib import Path
import select
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

from backend import lean_cgroup as cgroup
from backend import lean_cgroup_exec
from backend import lean_local_supervisor as supervisor
from tests.test_lean_local_artifact import profile
from tests.test_lean_local_inference_transport import reply

REASON = 'Linux supervisor requires fork, pidfd and no-follow'
GOOD = {'status': 'untrusted_text_with_snapshots', 'output_text': 'untrusted draft',
        'snapshots_match': True, 'exchange_attempted': True,
        'execution_allowed': False, 'certificate': False, 'error': None,
        'request_sha256': 'a' * 64}


class SupervisorPlatformTests(unittest.TestCase):
    def test_unsupported_host_closes_socket_without_fork(self):
        connection = socket.socket()
        with patch.object(supervisor, 'supported', return_value=False), \
             patch.object(supervisor, '_phase') as phase:
            result = supervisor.supervise_response(profile(b'weights'), connection,
                                                     group=None, observation={})
        self.assertEqual(result['error'], 'supervisor_platform_unsupported')
        self.assertEqual(connection.fileno(), -1)
        self.assertEqual(result['cleanup_status'], 'not_owned')
        self.assertIsNone(result['output_text'])
        phase.assert_not_called()

    def test_skip_classification_is_exact(self):
        from scripts.atlas_ci_report import classify_skip
        name = 'tests.test_lean_local_supervisor.NativeSupervisorTests.test_deadline_stops_blocked_observer'
        self.assertEqual(classify_skip(name, REASON), 'posix_native')
        self.assertEqual(classify_skip(name, REASON + ' changed'), 'unreviewed')
        self.assertEqual(classify_skip(name.replace('lean_local_supervisor', 'other'), REASON), 'unreviewed')


@unittest.skipUnless(supervisor.supported(), REASON)
class NativeSupervisorTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.group = cgroup.ProcessGroup(self.root / 'matlib-lean-one')
        self.group.path.mkdir()
        self.marker = self.root / 'cleaned'
        self.rootfd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
        self.addCleanup(os.close, self.rootfd)
        self.nsfd = os.open('/proc/self/ns/net', os.O_RDONLY | os.O_CLOEXEC)
        self.addCleanup(os.close, self.nsfd)
        self.options = dict(pid=os.getpid(), expected_runtime_sha256='0' * 64,
                            expected_manifest_sha256='0' * 64, model_root_fd=self.rootfd,
                            models_path=str(self.root), host_netns_fd=self.nsfd,
                            runtime_netns_fd=self.nsfd, source_bindings=(), model_input='data',
                            expected_profile_sha256='0' * 64, expected_input_sha256='0' * 64,
                            dependency_pins={'/fixture': 'a' * 64}, expected_task_limit=8)

    def invoke(self, *, observe=None, cleanup=None, deadline=None, options=None, raw=None, connection=None):
        def remove(group):
            self.marker.write_text('cleanup', encoding='ascii')
            group.path.rmdir()
            return True
        connection = socket.socket() if connection is None else connection
        children = []
        actual_fork = os.fork
        def fork():
            pid = actual_fork()
            if pid:
                children.append(pid)
            return pid
        with patch.object(cgroup, 'CGROUP_MOUNT', self.root), \
             patch.object(cgroup.ProcessGroup, 'kill_and_remove', cleanup or remove), \
             patch.object(supervisor.observer, 'observe_response', side_effect=observe, return_value=GOOD), \
             patch.object(os, 'fork', side_effect=fork):
            result = supervisor.supervise_response(
                profile(b'weights') if raw is None else raw, connection, group=self.group,
                observation=self.options if options is None else options,
                outer_deadline=time.monotonic() + 0.6 if deadline is None else deadline)
        self.assertEqual(connection.fileno(), -1)
        self.assertTrue(os.fstat(self.rootfd).st_ino)
        self.assertTrue(os.fstat(self.nsfd).st_ino)
        for pid in children:
            with self.assertRaises(ChildProcessError):
                os.waitpid(pid, os.WNOHANG)
        self.assertFalse(result['execution_allowed'])
        self.assertFalse(result['certificate'])
        if result['status'] == 'blocked':
            self.assertIsNone(result['output_text'])
        return result

    def test_text_is_published_only_after_group_removal(self):
        result = self.invoke()
        self.assertEqual(result['status'], 'untrusted_text_after_cleanup', result)
        self.assertEqual(result['output_text'], GOOD['output_text'])
        self.assertTrue(self.marker.is_file())
        self.assertFalse(self.group.path.exists())
        self.assertTrue(result['observer_completed'])
        self.assertTrue(result['runtime_group_removed'])

    def test_actual_observer_and_tcp_with_synthetic_isolation_and_cleanup(self):
        code = """
import socket, sys
s = socket.socket(); s.bind(('127.0.0.1', 0)); s.listen(1)
print(s.getsockname()[1], flush=True)
c, _ = s.accept(); print('accepted', flush=True)
data = b''
while b'\\r\\n\\r\\n' not in data:
    part = c.recv(4096)
    if not part: raise RuntimeError('missing request')
    data += part
head, _, body = data.partition(b'\\r\\n\\r\\n')
length = int(next(line.split(b':', 1)[1] for line in head.split(b'\\r\\n') if line.startswith(b'Content-Length:')))
while len(body) < length:
    part = c.recv(4096)
    if not part: raise RuntimeError('missing body')
    body += part
c.sendall(bytes.fromhex(sys.argv[1])); c.shutdown(socket.SHUT_WR)
sys.stdin.buffer.read()
c.close(); s.close()
"""
        with subprocess.Popen([sys.executable, '-I', '-c', code, reply().hex()],
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as server:
            try:
                self.assertTrue(select.select([server.stdout], [], [], 5)[0])
                port = int(server.stdout.readline())
                connection = socket.create_connection(('127.0.0.1', port), timeout=3)
                self.assertTrue(select.select([server.stdout], [], [], 5)[0])
                self.assertEqual(server.stdout.readline(), b'accepted\n')
                source = self.root / 'source.tex'
                source.write_bytes(b'complete source\n')
                with open(f'/proc/{server.pid}/exe', 'rb') as binary:
                    pin = hashlib.file_digest(binary, 'sha256').hexdigest()
                raw, text = profile(b'weights'), 'complete input'
                options = {**self.options, 'pid': server.pid, 'expected_runtime_sha256': pin,
                           'source_bindings': ((source, hashlib.sha256(source.read_bytes()).hexdigest()),),
                           'model_input': text, 'expected_profile_sha256': hashlib.sha256(raw).hexdigest(),
                           'expected_input_sha256': hashlib.sha256(text.encode()).hexdigest()}
                observed = supervisor.observer
                actual = observed.observe_response
                memory = dict(status='memory_group_snapshot_observed', memory_group_identity=(1, 2),
                              memory_limit_bytes=8192 * 1024**2, cpu_quota_us=400000, cpu_period_us=100000,
                              member_pids=(server.pid,), member_count=1, task_limit=8, task_count=1)
                with patch.object(observed.store, 'verify_store', return_value=dict(
                        status='store_snapshot_verified', store_read_only_observed=True,
                        store_launch_path_observed=True, manifest_sha256='0' * 64,
                        verified_blob_count=3, verified_bytes=20)), \
                     patch.object(observed.cgroup, 'observe_process_memory_group', return_value=memory), \
                     patch.object(observed.network, 'observe_network_namespace', return_value=dict(
                        status='network_namespace_snapshot_observed', network_namespace_identity=(4, 5))), \
                     patch.object(observed.maps, 'observe_executable_maps', return_value=dict(
                        status='executable_maps_snapshot_observed', mappings_snapshot_observed=True,
                        snapshot_sha256='b' * 64, verified_file_count=1, verified_bytes=20)), \
                     patch.object(observed.wire, '_PORT', port), \
                     patch.object(observed.peer.wire, '_PORT', port):
                    result = self.invoke(observe=actual, options=options, raw=raw, connection=connection,
                                         deadline=time.monotonic() + 3)
                self.assertEqual(result['status'], 'untrusted_text_after_cleanup', result)
                self.assertTrue(result['output_text'])
                self.assertTrue(self.marker.exists())
            finally:
                server.stdin.close()
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait(timeout=5)

    def test_deadline_stops_blocked_observer(self):
        started = time.monotonic()
        result = self.invoke(observe=lambda *a, **k: time.sleep(10), deadline=started + 0.15)
        self.assertLess(time.monotonic() - started, 1.5)
        self.assertEqual(result['error'], 'supervisor_deadline_exceeded')
        self.assertFalse(result['observer_completed'])
        self.assertTrue(result['runtime_group_removed'])

    def test_completion_observed_after_deadline_is_not_accepted(self):
        actual = supervisor.identity._exited
        delayed = False
        def late_exit(fd):
            nonlocal delayed
            exited = actual(fd)
            if exited and not delayed:
                delayed = True
                time.sleep(0.2)
            return exited
        with patch.object(supervisor.identity, '_exited', side_effect=late_exit):
            result = self.invoke(deadline=time.monotonic() + 0.1)
        self.assertEqual(result['error'], 'supervisor_deadline_exceeded')
        self.assertFalse(result['observer_completed'])
        self.assertTrue(result['runtime_group_removed'])

    def test_cleanup_failure_withholds_complete_text(self):
        def fail(group):
            raise cgroup.CgroupUnavailable('synthetic refusal')
        result = self.invoke(cleanup=fail)
        self.assertEqual(result['error'], 'supervisor_cleanup_unconfirmed')
        self.assertTrue(result['observer_completed'])
        self.assertFalse(result['runtime_group_removed'])

    def test_cleanup_itself_has_a_separate_bounded_budget(self):
        started = time.monotonic()
        with patch.object(supervisor, 'CLEANUP_SECONDS', 0.15):
            result = self.invoke(cleanup=lambda group: time.sleep(10))
        self.assertLess(time.monotonic() - started, 1.5)
        self.assertEqual(result['error'], 'supervisor_cleanup_unconfirmed')

    def test_observer_failure_still_removes_group(self):
        def fail(*args, **kwargs):
            raise OSError('synthetic observation failure')
        result = self.invoke(observe=fail)
        self.assertEqual(result['error'], 'supervisor_child_failed')
        self.assertTrue(result['runtime_group_removed'])

    def test_group_replacement_is_never_killed_as_the_original(self):
        def replace(*args, **kwargs):
            self.group.path.rename(self.root / 'retired')
            self.group.path.mkdir()
            return GOOD
        result = self.invoke(observe=replace)
        self.assertEqual(result['error'], 'supervisor_cleanup_unconfirmed')
        self.assertFalse(self.marker.exists())

    def test_oversized_result_is_rejected_after_cleanup(self):
        result = self.invoke(observe=lambda *a, **k: {**GOOD, 'output_text': 'x' * supervisor.MAX_RESULT_BYTES})
        self.assertEqual(result['error'], 'supervisor_result_exceeded')
        self.assertTrue(result['runtime_group_removed'])

    def test_authority_or_incomplete_positive_result_cannot_escape(self):
        result = self.invoke(observe=lambda *a, **k: {**GOOD, 'certificate': True})
        self.assertEqual(result['error'], 'supervisor_observation_rejected')
        self.assertTrue(result['runtime_group_removed'])

    def test_invalid_unicode_or_missing_request_pin_withholds_text(self):
        for change in ({'output_text': '\ud800'}, {'request_sha256': None}):
            self.group.path.mkdir(exist_ok=True)
            with self.subTest(change=change):
                result = self.invoke(observe=lambda *a, **k: {**GOOD, **change})
                self.assertEqual(result['error'], 'supervisor_observation_rejected')
                self.assertTrue(result['runtime_group_removed'])

    def test_observer_descendant_holding_pipe_cannot_extend_deadline(self):
        descendant_file = self.root / 'observer-descendant'
        def fork_descendant(*args, **kwargs):
            pid = os.fork()
            if pid == 0:
                time.sleep(10)
                os._exit(0)
            descendant_file.write_text(str(pid), encoding='ascii')
            return GOOD
        result = self.invoke(observe=fork_descendant, deadline=time.monotonic() + 0.2)
        self.assertEqual(result['error'], 'supervisor_deadline_exceeded')
        self.assertTrue(result['runtime_group_removed'])
        try:
            fd = os.pidfd_open(int(descendant_file.read_text()))
        except ProcessLookupError:
            return  # Already reaped by init is stronger than an exited pidfd.
        try:
            self.assertTrue(supervisor.identity._exited(fd))
        finally:
            os.close(fd)

    def test_pidfd_allocation_failure_still_reaps_its_own_children(self):
        with patch.object(os, 'pidfd_open', side_effect=OSError('synthetic allocation failure')):
            result = self.invoke()
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(result['cleanup_status'], 'unconfirmed')

    def test_single_thread_requirement_prevents_fork_or_group_ownership(self):
        with patch.object(supervisor, '_single_threaded', return_value=False), \
             patch.object(supervisor, '_phase') as phase:
            result = self.invoke()
        self.assertEqual(result['error'], 'supervisor_single_thread_required')
        self.assertEqual(result['cleanup_status'], 'not_owned')
        phase.assert_not_called()

    def test_controller_cannot_transfer_its_own_group(self):
        actual = supervisor._read
        def read(path, maximum):
            return b'0::/matlib-lean-one\n' if path == '/proc/self/cgroup' else actual(path, maximum)
        with patch.object(supervisor, '_read', side_effect=read):
            result = self.invoke()
        self.assertEqual(result['error'], 'supervisor_inside_runtime_group')
        self.assertEqual(result['cleanup_status'], 'not_owned')
        self.assertFalse(self.marker.exists())

    def test_outer_deadline_cannot_extend_profile_timeout(self):
        raw = json.loads(profile(b'weights'))
        raw['limits']['timeout_seconds'] = 1
        started = time.monotonic()
        result = self.invoke(raw=json.dumps(raw).encode(), deadline=started + 10,
                             observe=lambda *a, **k: time.sleep(10))
        self.assertEqual(result['error'], 'supervisor_deadline_exceeded')
        self.assertLess(time.monotonic() - started, 2)
        self.assertTrue(result['runtime_group_removed'])

    def test_invalid_request_still_cleans_the_owned_group(self):
        result = self.invoke(options={})
        self.assertEqual(result['error'], 'supervisor_observation_invalid')
        self.assertTrue(result['runtime_group_removed'])

    def test_oversized_input_is_rejected_before_observer_allocation(self):
        options = {**self.options, 'model_input': 'x' * 32769}
        result = self.invoke(options=options)
        self.assertEqual(result['error'], 'supervisor_input_limit_exceeded')
        self.assertFalse(result['observer_completed'])
        self.assertTrue(result['runtime_group_removed'])


@unittest.skipUnless(supervisor.supported(), REASON)
class NativeCgroupSupervisorTests(unittest.TestCase):
    def test_runtime_group_is_removed_after_success_and_deadline(self):
        if not cgroup.available():
            self.skipTest('No delegated memory controller on this host')
        # Observer evidence is synthetic; group, leader, descendant, pidfds,
        # timeout and cgroup.kill/removal are actual Linux operations.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            rootfd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
            nsfd = os.open('/proc/self/ns/net', os.O_RDONLY | os.O_CLOEXEC)
            try:
                for blocked in (False, True):
                    with self.subTest(blocked=blocked):
                        try:
                            group = cgroup.ProcessGroup.create(512, task_limit=8)
                        except cgroup.CgroupUnavailable:
                            self.skipTest('No delegated pids controller or task limit unavailable')
                        code = "import subprocess,sys; p=subprocess.Popen([sys.executable,'-I','-c','import time; time.sleep(60)']); print(p.pid,flush=True); sys.stdin.buffer.read()"
                        command = [sys.executable, str(Path(lean_cgroup_exec.__file__)), str(group.path),
                                   '--', sys.executable, '-I', '-c', code]
                        try:
                            with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                                  stderr=subprocess.PIPE) as child:
                                try:
                                    self.assertTrue(select.select([child.stdout], [], [], 5)[0])
                                    descendant = int(child.stdout.readline())
                                    fd = os.pidfd_open(descendant)
                                    try:
                                        options = dict(pid=child.pid, expected_runtime_sha256='0' * 64,
                                            expected_manifest_sha256='0' * 64, model_root_fd=rootfd,
                                            models_path=str(root), host_netns_fd=nsfd, runtime_netns_fd=nsfd,
                                            source_bindings=(), model_input='data', expected_profile_sha256='0' * 64,
                                            expected_input_sha256='0' * 64, dependency_pins={'/fixture': 'a' * 64},
                                            expected_task_limit=8)
                                        with patch.object(supervisor.observer, 'observe_response',
                                            side_effect=(lambda *a, **k: time.sleep(10)) if blocked else None,
                                            return_value=GOOD):
                                            result = supervisor.supervise_response(profile(b'weights'), socket.socket(),
                                                group=group, observation=options, outer_deadline=time.monotonic() + 0.25)
                                        self.assertTrue(result['runtime_group_removed'], result)
                                        self.assertFalse(group.path.exists())
                                        self.assertTrue(supervisor.identity._exited(fd))
                                        self.assertEqual(result['status'], 'blocked' if blocked else 'untrusted_text_after_cleanup')
                                    finally:
                                        os.close(fd)
                                finally:
                                    child.stdin.close()
                                    child.wait(timeout=5)
                        finally:
                            if group.path.exists():
                                group.kill_and_remove()
            finally:
                os.close(nsfd)
                os.close(rootfd)
