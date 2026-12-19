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
import sys
import time

from backend import lean_local_launcher as launcher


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


def exercise(directory: Path, host_pid: int, original_group: Path, prepared_sha256: str):
    """Fixed CI cases through the backend controller, with real OS checks."""
    from scripts.lean_native_netns_ci import require, fixture_profile, TASK_LIMIT

    with (directory / 'prepared.json').open('rb') as stream:
        raw = stream.read(65537)
    require(len(raw) <= 65536 and hashlib.sha256(raw).hexdigest() == prepared_sha256,
            'host-prepared fixture changed')
    prepared = json.loads(raw)
    parent = original_group.parent
    require(str(parent) == prepared['service']['path'], 'wrong prepared service')
    client = parent / 'client'
    (client / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
    previous = os.environ.get('MATLIB_LEAN_CGROUP_PARENT')
    os.environ['MATLIB_LEAN_CGROUP_PARENT'] = str(parent)
    try:
        with open(f'/proc/{host_pid}/ns/net', 'rb') as host, \
             open('/proc/self/ns/net', 'rb') as target:
            root = os.open(directory / 'models', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
            try:
                profile = fixture_profile()
                text = prepared['input']
                base = dict(schema_version=1, profile_sha256=hashlib.sha256(profile).hexdigest(),
                    runtime_sha256=prepared['runtime_pin'], manifest_sha256=prepared['manifest_pin'],
                    executable=str(directory / 'fixture'), models=str(directory / 'models'),
                    private_home=str(directory / 'home'), input=text,
                    input_sha256=hashlib.sha256(text.encode()).hexdigest(),
                    source_bindings=[[str(directory / 'source.txt'), prepared['source_pin']]],
                    dependency_pins=prepared['dependencies'], task_limit=TASK_LIMIT,
                    deadline=prepared['deadline'], service=prepared['service'])
                for case in ('success', 'bad_binary', 'bad_prepared', 'bad_input', 'bad_service', 'timeout'):
                    description = json.loads(json.dumps(base))
                    if case == 'bad_binary':
                        description['runtime_sha256'] = '0' * 64
                    if case == 'bad_input':
                        description['input_sha256'] = '0' * 64
                    if case == 'bad_service':
                        description['service']['identity'][1] += 1
                    payload = json.dumps(description).encode('ascii')
                    pin = '0' * 64 if case == 'bad_prepared' else hashlib.sha256(payload).hexdigest()
                    (directory / 'home/mode').write_text(case, encoding='ascii')
                    result = launcher.run_prepared(profile, payload, expected_prepared_sha256=pin,
                        model_root_fd=root, host_netns_fd=host.fileno(), runtime_netns_fd=target.fileno(),
                        outer_deadline=min(prepared['deadline'], time.monotonic()+.8)
                        if case == 'timeout' else prepared['deadline'])
                    no_child = case in ('bad_prepared', 'bad_input', 'bad_service')
                    require(result['child_spawned'] is not no_child, 'wrong launch stage: ' + str(result))
                    require(result['runtime_reaped'] is not no_child, 'runtime not reaped: ' + str(result))
                    require(result['launcher_cleanup_status'] == ('not_started' if no_child else 'group_removed'),
                            'controller cleanup unconfirmed: ' + str(result))
                    require(not result['execution_allowed'] and not result['certificate'], 'controller gained authority')
                    if case == 'success':
                        require(result['status'] == 'untrusted_text_after_cleanup'
                                and result['output_text'] == 'synthetic draft only',
                                'backend controller failed: ' + str(result))
                    else:
                        errors = {'bad_binary': {'runtime_binary_digest_mismatch'},
                                  'bad_prepared': {'launcher_prepared_digest_mismatch'},
                                  'bad_input': {'launcher_io_or_input_error'},
                                  'bad_service': {'launcher_service_replaced'},
                                  'timeout': {'launcher_deadline_exceeded', 'supervisor_deadline_exceeded',
                                              'inference_transport_timeout', 'inference_observation_timeout'}}
                        require(result['status'] == 'blocked' and result['output_text'] is None
                                and result['error'] in errors[case], 'wrong controller refusal: ' + str(result))
                    require(all(not entry.name.startswith('matlib-lean-') or entry == original_group
                                for entry in parent.iterdir()), 'controller left a runtime group')
                    print('ATLAS_NATIVE_PIPELINE_PASS ' + json.dumps({'case': case, **result}),
                          file=sys.stderr, flush=True)
                # All borrowed descriptors remain caller-owned.
                for fd in (root, host.fileno(), target.fileno()):
                    os.fstat(fd)
            finally:
                os.close(root)
    finally:
        (original_group / 'cgroup.procs').write_text(str(os.getpid()), encoding='ascii')
        if previous is None:
            os.environ.pop('MATLIB_LEAN_CGROUP_PARENT', None)
        else:
            os.environ['MATLIB_LEAN_CGROUP_PARENT'] = previous
