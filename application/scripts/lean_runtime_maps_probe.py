"""Trusted self-process probe under externally installed read-only mounts.

Run only in the dedicated systemd fixture from CI/local WSL. This measures
the trusted Python host, not a model or a prelaunch production dependency lock.
It never starts another process, connects to a service, or authorizes inference.
"""
from __future__ import annotations

import hashlib
import json
import os
import time

from backend import lean_local_runtime_maps as maps


def main():
    if not maps.identity.supported() or os.getuid() == 0:
        raise RuntimeError('Unprivileged Linux fixture required')
    deadline = time.monotonic() + 20
    raw = json.dumps({
        'schema_version': 1, 'runtime': 'ollama', 'runtime_version': '0.40.18',
        'endpoint': 'http://127.0.0.1:11434/v1/responses', 'model': 'fixture:q4',
        'model_sha256': hashlib.sha256(b'not loaded').hexdigest(),
        'license_id': 'Apache-2.0', 'limits': {'ram_mib': 512, 'cpu_threads': 1,
            'timeout_seconds': 20, 'max_input_bytes': 1024, 'max_output_tokens': 16},
    }).encode('utf-8')
    with open('/proc/self/maps', 'rb') as stream:
        _, files = maps._parse_maps(stream.read(maps.MAX_MAP_BYTES + 1))
    pins, total = {}, 0
    for path in sorted(files):
        if time.monotonic() >= deadline:
            raise RuntimeError('Fixture baseline timeout')
        with open(path, 'rb') as stream:
            size = os.fstat(stream.fileno()).st_size
            if not 1 <= size <= maps.MAX_TOTAL_BYTES - total:
                raise RuntimeError('Fixture baseline budget exceeded')
            digest = hashlib.sha256()
            remaining = size
            while remaining:
                if time.monotonic() >= deadline:
                    raise RuntimeError('Fixture baseline timeout')
                data = stream.read(min(1024**2, remaining))
                if not data:
                    raise RuntimeError('Fixture baseline truncated')
                digest.update(data)
                remaining -= len(data)
            if stream.read(1):
                raise RuntimeError('Fixture baseline grew')
            pins[path] = digest.hexdigest()
            total += size
    result = maps.observe_executable_maps(raw, pid=os.getpid(), dependency_pins=pins,
                                          outer_deadline=deadline)
    if (result['status'] != 'executable_maps_snapshot_observed'
            or result['verified_file_count'] != len(pins)
            or result['verified_bytes'] != total
            or result['execution_allowed'] or result['certificate']):
        raise RuntimeError('Native mapping snapshot rejected: ' + str(result))
    bad = dict(pins)
    bad[next(iter(bad))] = '0' * 64
    refused = maps.observe_executable_maps(raw, pid=os.getpid(), dependency_pins=bad,
                                           outer_deadline=deadline)
    if (refused['status'] != 'blocked' or refused['error'] != 'runtime_binary_digest_mismatch'
            or refused['snapshot_sha256'] is not None):
        raise RuntimeError('Wrong dependency pin was not rejected')
    print('ATLAS_NATIVE_EXECUTABLE_MAPS_PASS ' + json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
