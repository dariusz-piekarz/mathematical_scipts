"""Pure procfs grammar and real Linux file/PID tests; mount flags are synthetic.

A separate native read-only-mount probe is required to establish actual mount
behavior. No model is started and no mapping result authorizes inference.
"""
import hashlib
import os
from pathlib import Path
import stat
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from backend import lean_local_runtime_maps as maps
from tests.test_lean_local_artifact import profile

REASON = 'Linux executable maps require pidfd and no-follow'
ROW = b'1000-2000 r-xp 00000000 08:01 123 /usr/lib/a.so\n'


class RuntimeMapsGrammarTests(unittest.TestCase):
    def test_exact_file_identity_and_kernel_exceptions(self):
        raw = ROW + b'2000-3000 r--p 00001000 08:01 123 /usr/lib/a.so\n'
        raw += b'3000-4000 r-xp 00000000 00:00 0 [vdso]\n'
        entries, files = maps._parse_maps(raw)
        self.assertEqual(files, {'/usr/lib/a.so': (8, 1, 123)})
        self.assertEqual(entries[0], (4096, 8192, 'r-xp', 0, (8, 1, 123), '/usr/lib/a.so'))
        self.assertEqual(len(entries), 2)

    def test_unbacked_writable_deleted_and_escaped_maps_are_rejected(self):
        for raw in (
            ROW.replace(b'r-xp', b'rwxp'), ROW.replace(b'/usr/lib/a.so', b'[heap]'),
            ROW.replace(b'/usr/lib/a.so', b'/usr/lib/a.so (deleted)'),
            ROW.replace(b'/usr/lib/a.so', b'/usr/lib/a\\012.so'),
            ROW.replace(b'/usr/lib/a.so', b'//usr/lib/a.so'),
            ROW.replace(b'/usr/lib/a.so', b'/usr/../lib/a.so'),
            ROW.replace(b'/usr/lib/a.so', b'[vdso]'), ROW.split(b' /usr')[0] + b'\n',
            ROW.replace(b'1000-2000', b'2000-1000'),
            ROW.replace(b'123 ', b'18446744073709551616 '),
        ):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                maps._parse_maps(raw)

    def test_conflicting_inode_and_inventory_limits(self):
        with self.assertRaisesRegex(ValueError, 'conflicting'):
            maps._parse_maps(ROW + ROW.replace(b'123 ', b'124 '))
        with patch.object(maps, 'MAX_MAP_BYTES', len(ROW)):
            self.assertTrue(maps._parse_maps(ROW))
            with self.assertRaises(ValueError):
                maps._parse_maps(ROW + b'\n')
        with patch.object(maps, 'MAX_MAP_ROWS', 1), self.assertRaises(ValueError):
            maps._parse_maps(ROW + ROW)
        with patch.object(maps, 'MAX_FILES', 1), self.assertRaises(ValueError):
            maps._parse_maps(ROW + ROW.replace(b'a.so', b'b.so'))

    def test_empty_malformed_and_kernel_only_inventory_is_rejected(self):
        for raw in (b'', None, 'text', b'invalid\n',
                    b'3000-4000 r-xp 00000000 00:00 0 [vdso]\n'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                maps._parse_maps(raw)

    def test_invalid_inputs_and_unsupported_host_do_not_open_files(self):
        raw = profile(b'weights')
        good = {'/usr/lib/a.so': '0' * 64}
        with patch.object(maps.os, 'open') as opener:
            for pins in ({}, [], {'//a': '0' * 64}, {'/a': 'invalid'}, {None: '0' * 64}):
                result = maps.observe_executable_maps(raw, pid=1, dependency_pins=pins)
                self.assertEqual(result['error'], 'mapping_dependency_pins_invalid')
            for pid in (True, 0, -1, 2**31):
                result = maps.observe_executable_maps(raw, pid=pid, dependency_pins=good)
                self.assertEqual(result['error'], 'invalid_process_id')
            self.assertEqual(maps.observe_executable_maps(b'{}', pid=1,
                dependency_pins=good)['error'], 'profile_invalid')
            with patch.object(maps.identity, 'supported', return_value=False):
                result = maps.observe_executable_maps(raw, pid=1, dependency_pins=good)
                self.assertEqual(result['error'], 'mapping_platform_unsupported')
            opener.assert_not_called()

    def test_only_exact_native_skips_are_classified(self):
        from scripts.atlas_ci_report import classify_skip
        name = 'tests.test_lean_local_runtime_maps.NativeRuntimeMapsTests.test_real_files_with_synthetic_read_only_mounts'
        self.assertEqual(classify_skip(name, REASON), 'posix_native')
        self.assertEqual(classify_skip(name, REASON + ' altered'), 'unreviewed')
        self.assertEqual(classify_skip(name.replace('NativeRuntimeMapsTests', 'OtherTests'), REASON), 'unreviewed')


@unittest.skipUnless(maps.identity.supported(), REASON)
class NativeRuntimeMapsTests(unittest.TestCase):
    def setUp(self):
        # Independently measured trusted Python fixture, not a model baseline.
        paths = {line.split(None, 5)[5].decode('utf-8')
                 for line in Path('/proc/self/maps').read_bytes().splitlines()
                 if b'x' in line.split()[1] and len(line.split(None, 5)) == 6
                 and line.split(None, 5)[5].startswith(b'/')}
        self.pins = {}
        for path in paths:
            with open(path, 'rb') as stream:
                self.pins[path] = hashlib.file_digest(stream, 'sha256').hexdigest()

    def verify(self, *, read_only=True, mount_hook=None, **changes):
        options = dict(pid=os.getpid(), dependency_pins=self.pins)
        options.update(changes)
        with patch.object(maps.os, 'fstatvfs', side_effect=mount_hook, return_value=SimpleNamespace(
                f_flag=os.ST_RDONLY if read_only else 0)):
            result = maps.observe_executable_maps(profile(b'weights'), **options)
        for flag in ('execution_allowed', 'certificate', 'model_verified', 'runtime_verified',
                     'runtime_version_verified', 'license_verified', 'limits_enforced',
                     'offline_verified', 'available', 'transport_available', 'model_called',
                     'automatic_fallback', 'external_transfer_allowed'):
            self.assertIs(result[flag], False)
        self.assertEqual(result['external_cost_minor_units'], 0)
        if result['status'] == 'blocked':
            self.assertFalse(result['mappings_snapshot_observed'])
            self.assertIsNone(result['snapshot_sha256'])
            self.assertEqual(result['verified_file_count'], 0)
            self.assertEqual(result['verified_bytes'], 0)
        return result

    def test_real_files_with_synthetic_read_only_mounts(self):
        result = self.verify()
        self.assertEqual(result['status'], 'executable_maps_snapshot_observed', result)
        self.assertEqual(result['verified_file_count'], len(self.pins))
        self.assertEqual(result['verified_bytes'], sum(Path(p).stat().st_size for p in self.pins))
        self.assertEqual(len(result['snapshot_sha256']), 64)

    def test_missing_pin_and_changed_digest_suppress_evidence(self):
        pins = dict(self.pins)
        pins.pop(next(iter(pins)))
        self.assertEqual(self.verify(dependency_pins=pins)['error'], 'mapping_dependency_unlisted')
        pins = dict(self.pins)
        pins[next(iter(pins))] = '0' * 64
        self.assertEqual(self.verify(dependency_pins=pins)['error'], 'runtime_binary_digest_mismatch')

    def test_writable_mount_and_aggregate_budget_block_hashing(self):
        with patch.object(maps.binary, 'verify_runtime_binary') as hasher:
            self.assertEqual(self.verify(read_only=False)['error'], 'mapping_mount_not_read_only')
            with patch.object(maps, 'MAX_TOTAL_BYTES', 1):
                self.assertEqual(self.verify()['error'], 'mapping_hash_budget_exceeded')
            hasher.assert_not_called()

    def test_shared_deadline_and_invalid_deadlines(self):
        deadline = time.monotonic() + 10
        with patch.object(maps.binary, 'verify_runtime_binary', wraps=maps.binary.verify_runtime_binary) as hasher:
            self.assertEqual(self.verify(outer_deadline=deadline)['status'], 'executable_maps_snapshot_observed')
            self.assertTrue(hasher.call_args_list)
            self.assertTrue(all(c.kwargs['outer_deadline'] == deadline for c in hasher.call_args_list))
        with patch.object(maps.os, 'open') as opener:
            for value in (True, float('nan'), float('inf'), 'bad', time.monotonic() - 1):
                self.assertEqual(self.verify(outer_deadline=value)['status'], 'blocked')
            opener.assert_not_called()

    def test_post_hash_mapping_change_and_process_exit_suppress_evidence(self):
        before = maps._parse_maps(Path('/proc/self/maps').read_bytes())
        after = (before[0] + (before[0][0],), before[1])
        with patch.object(maps, '_parse_maps', side_effect=[before, after]):
            self.assertEqual(self.verify()['error'], 'mapping_inventory_changed')
        exited = [False]
        actual = maps.binary.verify_runtime_binary
        def verify(*args, **kwargs):
            result = actual(*args, **kwargs)
            exited[0] = True
            return result
        with patch.object(maps.identity, '_exited', side_effect=lambda fd: exited[0]), \
             patch.object(maps.binary, 'verify_runtime_binary', side_effect=verify):
            self.assertEqual(self.verify()['error'], 'process_exited')

    def test_symlink_file_and_parent_are_rejected_before_hashing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            target = root / 'file.so'
            target.write_bytes(b'fixture')
            link = root / 'link.so'
            link.symlink_to(target)
            parent = root / 'parent'
            parent.symlink_to(root, target_is_directory=True)
            info = target.stat()
            key = os.major(info.st_dev), os.minor(info.st_dev), info.st_ino
            for path in (link, parent / 'file.so'):
                with self.subTest(path=path), \
                     patch.object(maps, '_parse_maps', return_value=((), {str(path): key})), \
                     patch.object(maps.binary, 'verify_runtime_binary') as hasher:
                    result = self.verify(dependency_pins={str(path): hashlib.sha256(b'fixture').hexdigest()})
                    self.assertEqual(result['error'], 'mapping_snapshot_io_or_input_error')
                    hasher.assert_not_called()

    def test_mount_becoming_writable_after_hash_suppresses_evidence(self):
        calls = 0
        def mount(fd):
            nonlocal calls
            calls += 1
            return SimpleNamespace(f_flag=os.ST_RDONLY if calls == 1 else 0)
        self.assertEqual(self.verify(mount_hook=mount)['error'], 'mapping_mount_not_read_only')

    def test_named_file_identity_change_after_hash_suppresses_evidence(self):
        actual = maps.os.stat
        def replaced(*args, **kwargs):
            info = actual(*args, **kwargs)
            if stat.S_ISREG(info.st_mode):
                return SimpleNamespace(st_dev=info.st_dev, st_ino=info.st_ino + 1,
                    st_mode=info.st_mode, st_size=info.st_size,
                    st_mtime_ns=info.st_mtime_ns, st_ctime_ns=info.st_ctime_ns)
            return info
        with patch.object(maps.os, 'stat', side_effect=replaced):
            self.assertEqual(self.verify()['error'], 'mapping_file_changed')
