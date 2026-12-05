"""Bounded, stateless Ollama Responses codec. No sockets or execution.

This prepares data for a future trusted supervisor; it grants no authority.
Source freshness, actual model identity, isolation and semantic review remain
separate. Unsupported replies fail closed instead of being executed as tools.
Protocol reference: ollama/ollama v0.40.18, openai/responses.go.
"""
from __future__ import annotations

import hashlib
import json

from backend import lean_local_runtime as runtime

MAX_REPLY_BYTES = 65_536
MAX_JSON_DEPTH = 16


def prepare_body(raw_profile: bytes, model_input: str, *,
                 expected_profile_sha256: str, expected_input_sha256: str) -> bytes:
    """Keep the complete input and bound the whole serialized HTTP body."""
    checked = runtime.validate_profile(raw_profile)
    if (checked['status'] != 'profile_validated'
            or checked['profile_sha256'] != expected_profile_sha256):
        raise ValueError('inference_profile_changed')
    if type(model_input) is not str or not model_input or len(model_input) > 32768:
        raise ValueError('inference_input_invalid')
    try:
        encoded = model_input.encode('utf-8')
    except UnicodeError as exc:
        raise ValueError('inference_input_invalid') from exc
    if hashlib.sha256(encoded).hexdigest() != expected_input_sha256:
        raise ValueError('inference_input_changed')
    profile = checked['profile']
    payload = {'model': profile['model'], 'input': model_input,
               'stream': False, 'store': False, 'tools': [],
               'tool_choice': 'none', 'parallel_tool_calls': False,
               'max_output_tokens': profile['limits']['max_output_tokens']}
    body = json.dumps(payload, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode('utf-8')
    if len(body) > profile['limits']['max_input_bytes']:
        raise ValueError('inference_envelope_too_large')
    return body


def _depth(raw: bytes) -> None:
    depth = 0
    quoted = escaped = False
    for byte in raw:
        if quoted:
            if escaped:
                escaped = False
            elif byte == 92:
                escaped = True
            elif byte == 34:
                quoted = False
        elif byte == 34:
            quoted = True
        elif byte in (91, 123):
            depth += 1
            if depth > MAX_JSON_DEPTH:
                raise ValueError('inference_reply_too_deep')
        elif byte in (93, 125):
            depth -= 1


def validate_reply(raw_profile: bytes, raw: bytes) -> dict:
    """Return untrusted text only; compilation and semantic review stay open."""
    checked = runtime.validate_profile(raw_profile)
    if checked['status'] != 'profile_validated':
        raise ValueError('inference_profile_invalid')
    if type(raw) is not bytes or not 1 <= len(raw) <= MAX_REPLY_BYTES:
        raise ValueError('inference_reply_size_invalid')
    _depth(raw)
    try:
        reply = json.loads(raw.decode('utf-8'), object_pairs_hook=runtime._unique_pairs,
                           parse_constant=runtime._invalid_constant)
    except (ValueError, RecursionError) as exc:
        raise ValueError('inference_reply_json_invalid') from exc
    if type(reply) is not dict:
        raise ValueError('inference_reply_invalid')
    profile = checked['profile']
    if (reply.get('object') != 'response' or reply.get('status') != 'completed'
            or reply.get('model') != profile['model'] or reply.get('error') is not None
            or reply.get('incomplete_details') is not None):
        raise ValueError('inference_reply_incomplete_or_mismatched')
    if (reply.get('store', False) is not False or reply.get('tools', []) != []
            or reply.get('previous_response_id') is not None
            or reply.get('conversation') is not None):
        raise ValueError('inference_reply_state_or_tools_forbidden')
    output = reply.get('output')
    if type(output) is not list or not 1 <= len(output) <= 8:
        raise ValueError('inference_reply_output_invalid')
    texts = []
    for message in output:
        if (type(message) is not dict or message.get('type') != 'message'
                or message.get('role') != 'assistant'
                or message.get('status') != 'completed'
                or set(message) - {'id', 'type', 'role', 'status', 'content'}):
            raise ValueError('inference_reply_message_invalid')
        content = message.get('content')
        if type(content) is not list or not 1 <= len(content) <= 8:
            raise ValueError('inference_reply_content_invalid')
        for item in content:
            if (type(item) is not dict or item.get('type') != 'output_text'
                    or set(item) - {'type', 'text', 'annotations', 'logprobs'}
                    or item.get('annotations', []) != [] or item.get('logprobs', []) != []
                    or type(item.get('text')) is not str):
                raise ValueError('inference_reply_nontext_forbidden')
            texts.append(item['text'])
    text = '\n'.join(texts)
    try:
        encoded = text.encode('utf-8')
    except UnicodeError as exc:
        raise ValueError('inference_reply_text_invalid') from exc
    if not text.strip() or len(encoded) > MAX_REPLY_BYTES:
        raise ValueError('inference_reply_text_invalid')
    usage = reply.get('usage')
    if (type(usage) is not dict or type(usage.get('output_tokens')) is not int
            or not 1 <= usage['output_tokens'] <= profile['limits']['max_output_tokens']):
        raise ValueError('inference_reply_token_limit_invalid')
    return {'status': 'untrusted_text_received', 'output_text': text,
            'reply_sha256': hashlib.sha256(raw).hexdigest(),
            'output_sha256': hashlib.sha256(encoded).hexdigest(),
            'reported_output_tokens': usage['output_tokens'],
            'candidate_status': 'needs_review', 'statement_status': 'unreviewed',
            'proof_status': 'not_run', 'execution_allowed': False, 'certificate': False}
