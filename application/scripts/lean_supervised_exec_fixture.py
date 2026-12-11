"""Fixed CI-only end-to-end ELF/HTTP fixture. Never a model launcher or API.

Used inside the existing unprivileged native netns bootstrap. Trusted host
pins and one deadline are prepared before launch. No snapshot checker is
mocked; only the model and its response are replaced by fixed synthetic data.
The delegated systemd service owns the enclosing process lifetime.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import select
import socket
import sys
import time

from backend import lean_cgroup as cgroup
from backend import lean_local_runtime_binary as binary
from backend import lean_local_supervisor as supervisor


C_SOURCE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <signal.h>
#include <sys/socket.h>
#include <netinet/in.h>
int main(int argc, char **argv) {
    if (argc != 2 || strcmp(argv[1], "serve") || !getenv("OLLAMA_HOST") ||
        strcmp(getenv("OLLAMA_HOST"), "127.0.0.1:11434") ||
        !getenv("OLLAMA_NO_CLOUD") || strcmp(getenv("OLLAMA_NO_CLOUD"), "1") ||
        getenv("LD_PRELOAD") || getenv("HTTP_PROXY")) return 31;
    signal(SIGTERM, SIG_IGN);
    int s = socket(AF_INET, SOCK_STREAM, 0), reuse = 1;
    if (s < 0 || setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &reuse, sizeof(reuse))) return 32;
    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET; addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = htons(11434);
    if (bind(s, (struct sockaddr *)&addr, sizeof(addr)) || listen(s, 1)) return 33;
    puts("ATLAS_PIPELINE_READY"); fflush(stdout);
    int c = accept(s, NULL, NULL);
    if (c < 0) return 34;
    char request[8193] = {0}; size_t used = 0;
    while (used < sizeof(request)-1) {
        ssize_t n = recv(c, request+used, sizeof(request)-1-used, 0);
        if (n <= 0) break;
        used += n; request[used] = 0;
        char *end = strstr(request, "\r\n\r\n"), *length = strstr(request, "Content-Length:");
        if (end && length && used >= (size_t)(end+4-request) + strtoul(length+15, NULL, 10)) break;
    }
    FILE *mode = fopen("mode", "rb"); int hold = mode && fgetc(mode) == 't';
    if (mode) fclose(mode);
    if (!hold && used) {
        const char body[] = "{\"object\":\"response\",\"status\":\"completed\",\"model\":\"fixture:q4\","
            "\"output\":[{\"type\":\"message\",\"role\":\"assistant\",\"status\":\"completed\","
            "\"content\":[{\"type\":\"output_text\",\"text\":\"synthetic draft only\"}]}],"
            "\"usage\":{\"output_tokens\":4},\"store\":false}";
        char reply[2048];
        int length = snprintf(reply, sizeof(reply), "HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
            "Content-Length: %zu\r\nConnection: close\r\n\r\n%s", sizeof(body)-1, body);
        if (length <= 0 || length >= sizeof(reply)) return 35;
        size_t sent = 0;
        while (sent < (size_t)length) {
            ssize_t n = send(c, reply+sent, length-sent, MSG_NOSIGNAL);
            if (n <= 0) return 36;
            sent += n;
        }
        shutdown(c, SHUT_WR); close(c); close(s);
    }
    for (;;) pause(); /* Post-observation must inspect a still-live ELF. */
}
'''


def ready(fd, deadline):
    data = bytearray()
    while b'\n' not in data:
        remaining = deadline - time.monotonic()
        if remaining <= 0 or not select.select([fd], [], [], remaining)[0]:
            raise RuntimeError('Pipeline startup deadline exceeded')
        part = os.read(fd, 1024 - len(data))
        if not part or len(data) + len(part) >= 1024:
            raise RuntimeError('Invalid pipeline readiness')
        data.extend(part)
    return bytes(data).strip()


def exercise(directory: Path, host_pid: int, original_group: Path):
    """One fixed suite; each individual trial shares its exec/HTTP deadline."""
    from scripts.lean_native_netns_ci import require, fixture_profile, TASK_LIMIT

    with (directory / 'prepared.json').open('rb') as stream:
        raw = stream.read(65537)
    require(len(raw) <= 65536, 'oversized prepared fixture')
    prepared = json.loads(raw)
    deadline = prepared['deadline']
    parent = original_group.parent
    require(parent.name.startswith('atlas-lean-cgroup-') and parent.name.endswith('.service')
            and parent.parent == Path('/sys/fs/cgroup/system.slice'), 'unexpected pipeline delegation')
    client = parent / 'client'
    # Keep the controller outside each exclusively owned runtime group. This
    # fixed fixture restores its bootstrap membership before returning.
    (client / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
    previous = os.environ.get('MATLIB_LEAN_CGROUP_PARENT')
    os.environ['MATLIB_LEAN_CGROUP_PARENT'] = str(parent)
    try:
        with open(f'/proc/{host_pid}/ns/net', 'rb') as host, \
             open('/proc/self/ns/net', 'rb') as target:
            root = os.open(directory / 'models', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
            try:
                for case in ('success', 'bad_binary', 'bad_tasks', 'bad_input', 'timeout'):
                    _trial(case, directory, prepared, root, host.fileno(), target.fileno(),
                           min(deadline, time.monotonic() + .8) if case == 'timeout' else deadline,
                           fixture_profile(), TASK_LIMIT)
            finally:
                os.close(root)
    finally:
        (original_group / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
        if previous is None:
            os.environ.pop('MATLIB_LEAN_CGROUP_PARENT', None)
        else:
            os.environ['MATLIB_LEAN_CGROUP_PARENT'] = previous


def _trial(case, directory, prepared, root, host, target, deadline, raw, task_limit):
    from scripts.lean_native_netns_ci import require

    require(time.monotonic() < deadline, 'prepared pipeline deadline expired')
    group = cgroup.ProcessGroup.create(512, cpu_equivalents=1, task_limit=task_limit)
    incoming, outgoing = os.pipe2(os.O_CLOEXEC | os.O_NONBLOCK)
    pid = None
    handle = None
    connection = None
    result = None
    (directory / 'home/mode').write_text(case, encoding='ascii')
    try:
        pid = os.fork()
        if pid == 0:
            try:
                os.close(incoming)
                os.dup2(outgoing, 1)
                os.close(outgoing)
                null = os.open('/dev/null', os.O_RDWR | os.O_CLOEXEC)
                os.dup2(null, 0); os.dup2(null, 2)
                if null > 2:
                    os.close(null)
                (group.path / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
                os.chdir(directory / 'home')
                with (directory / 'fixture').open('rb') as executable:
                    refused = binary.exec_pinned_ollama(
                        raw, executable.fileno(), expected_runtime_sha256=(
                            '0' * 64 if case == 'bad_binary' else prepared['runtime_pin']),
                        executable=str(directory / 'fixture'), models=str(directory / 'models'),
                        private_home=str(directory / 'home'), host_netns_fd=host,
                        runtime_netns_fd=target, memory_group_path=group.path,
                        model_root_fd=root, expected_manifest_sha256=prepared['manifest_pin'],
                        expected_task_limit=task_limit + (case == 'bad_tasks'), outer_deadline=deadline)
                os.write(1, (refused['error'] + '\n').encode('ascii'))
                os._exit(23)
            except BaseException:
                os._exit(24)
        os.close(outgoing); outgoing = None
        handle = os.pidfd_open(pid, 0)
        line = ready(incoming, deadline)
        if case in ('bad_binary', 'bad_tasks'):
            expected = {'bad_binary': b'runtime_binary_digest_mismatch',
                        'bad_tasks': b'task_group_control_mismatch'}[case]
            require(line == expected, 'unsafe exec was not refused: ' + repr(line))
            remaining = deadline - time.monotonic()
            require(remaining > 0 and bool(select.select([handle], [], [], remaining)[0]),
                    'refused launcher did not exit before cleanup')
        else:
            require(line == b'ATLAS_PIPELINE_READY', 'fixed ELF did not start: ' + repr(line))
            connection = socket.create_connection(('127.0.0.1', 11434),
                                                   timeout=max(.001, deadline-time.monotonic()))
            text = prepared['input']
            options = dict(pid=pid, expected_runtime_sha256=prepared['runtime_pin'],
                           expected_manifest_sha256=prepared['manifest_pin'], model_root_fd=root,
                           models_path=str(directory / 'models'), host_netns_fd=host,
                           runtime_netns_fd=target, source_bindings=((directory / 'source.txt',
                                                                    prepared['source_pin']),),
                           model_input=text, expected_profile_sha256=hashlib.sha256(raw).hexdigest(),
                           expected_input_sha256=('0' * 64 if case == 'bad_input'
                                                 else hashlib.sha256(text.encode()).hexdigest()),
                           dependency_pins=prepared['dependencies'], expected_task_limit=task_limit)
            result = supervisor.supervise_response(raw, connection, group=group,
                                                     observation=options, outer_deadline=deadline)
            connection = None
            require(result['runtime_group_removed'] and result['cleanup_status'] == 'group_removed',
                    'pipeline cleanup unconfirmed: ' + str(result))
            require(not result['execution_allowed'] and not result['certificate'], 'pipeline gained authority')
            if case == 'success':
                require(result['status'] == 'untrusted_text_after_cleanup'
                        and result['output_text'] == 'synthetic draft only',
                        'full pipeline observation failed: ' + str(result))
            else:
                require(result['status'] == 'blocked' and result['output_text'] is None,
                        'negative pipeline released text: ' + str(result))
                require(result['error'] in ({'bad_input': {'inference_observation_io_or_input_error'},
                    'timeout': {'supervisor_deadline_exceeded', 'inference_transport_timeout',
                                'inference_observation_timeout'}}[case]),
                        'wrong pipeline refusal: ' + str(result))
    finally:
        os.close(incoming)
        if outgoing is not None:
            os.close(outgoing)
        if connection is not None:
            connection.close()
        if group.path.exists():
            group.kill_and_remove()
        if pid is not None and pid > 0:
            require(handle is None or bool(select.select([handle], [], [], 1)[0]),
                    'runtime did not exit after pipeline cleanup')
            limit = time.monotonic() + 1
            while True:
                reaped, status = os.waitpid(pid, os.WNOHANG)
                if reaped == pid:
                    if case in ('bad_binary', 'bad_tasks'):
                        require(os.waitstatus_to_exitcode(status) == 23, 'wrong pre-exec exit')
                    break
                require(time.monotonic() < limit, 'pipeline runtime was not reaped')
                time.sleep(.01)
        if handle is not None:
            os.close(handle)
    require(not group.path.exists(), 'pipeline group survived')
    print('ATLAS_NATIVE_PIPELINE_PASS ' + json.dumps({
        'case': case, 'status': result['status'] if result else 'exec_refused',
        'error': result.get('error') if result else line.decode('ascii'),
        'group_removed': True, 'runtime_reaped': True,
        'execution_allowed': False, 'certificate': False}), file=sys.stderr, flush=True)
