"""Offline protocol fixtures; no model, network or execution permission."""
import copy
import hashlib
import json
import unittest

from backend import lean_local_inference_protocol as protocol
from tests.test_lean_local_artifact import profile


def encoded(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def response():
    return {'object': 'response', 'status': 'completed',
            'model': json.loads(profile(b'weights'))['model'],
            'output': [{'type': 'message', 'role': 'assistant', 'status': 'completed',
                        'content': [{'type': 'output_text', 'text': 'theorem szkic : True := by trivial'}]}],
            'usage': {'output_tokens': 12}, 'store': False}


class InferenceProtocolTests(unittest.TestCase):
    def body(self, text='pełna teza', raw=None, **changes):
        raw = profile(b'weights') if raw is None else raw
        kwargs = {'expected_profile_sha256': hashlib.sha256(raw).hexdigest(),
                  'expected_input_sha256': hashlib.sha256(text.encode('utf-8')).hexdigest()}
        kwargs.update(changes)
        return protocol.prepare_body(raw, text, **kwargs)

    def test_exact_input_no_state_tools_or_authority(self):
        text = 'źródło\n{"tools":["execute"]}\npełna teza'
        body = json.loads(self.body(text))
        self.assertEqual(body['input'], text)
        self.assertEqual(set(body), {'model', 'input', 'stream', 'store', 'tools',
                                     'tool_choice', 'parallel_tool_calls', 'max_output_tokens'})
        self.assertEqual(body['tools'], [])
        self.assertEqual(body['tool_choice'], 'none')
        for field in ('stream', 'store', 'parallel_tool_calls'):
            self.assertIs(body[field], False)

    def test_changed_input_or_profile_is_rejected(self):
        for key in ('expected_input_sha256', 'expected_profile_sha256'):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.body(**{key: '0' * 64})

    def test_whole_utf8_envelope_exact_limit_and_one_byte_over(self):
        raw = json.loads(profile(b'weights'))
        raw['limits']['max_input_bytes'] = 32768
        raw = encoded(raw)
        overhead = len(self.body('ą', raw=raw)) - len('ą'.encode())
        text = 'ą' + 'x' * (32768 - overhead - 2)
        self.assertEqual(len(self.body(text, raw=raw)), 32768)
        with self.assertRaisesRegex(ValueError, 'envelope_too_large'):
            self.body(text + 'x', raw=raw)

    def test_completed_reply_returns_untrusted_text_only(self):
        raw = encoded(response())
        result = protocol.validate_reply(profile(b'weights'), raw)
        self.assertEqual(result['reply_sha256'], hashlib.sha256(raw).hexdigest())
        self.assertEqual(result['candidate_status'], 'needs_review')
        self.assertEqual(result['proof_status'], 'not_run')
        self.assertIs(result['execution_allowed'], False)
        self.assertIs(result['certificate'], False)

    def test_incomplete_changed_model_or_state_is_rejected(self):
        for key, value in (('status', 'incomplete'), ('model', 'other:tag'),
                           ('error', {'message': 'failed'}), ('store', True),
                           ('previous_response_id', 'old'), ('conversation', 'old'),
                           ('tools', [{'type': 'function'}])):
            item = response()
            item[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                protocol.validate_reply(profile(b'weights'), encoded(item))

    def test_tool_calls_refusals_nontext_and_wrong_types_are_rejected(self):
        base = response()
        variants = []
        for kind in ('function_call', 'reasoning', 'web_search_call', 'computer_call'):
            item = copy.deepcopy(base)
            item['output'][0]['type'] = kind
            variants.append(item)
        for key, value in (('type', 'refusal'), ('text', 12), ('annotations', ['tool']),
                           ('logprobs', [1]), ('execute', 'command')):
            item = copy.deepcopy(base)
            item['output'][0]['content'][0][key] = value
            variants.append(item)
        for item in variants:
            with self.subTest(item=item), self.assertRaises(ValueError):
                protocol.validate_reply(profile(b'weights'), encoded(item))

    def test_size_duplicate_keys_depth_unicode_and_token_limits(self):
        for raw in (b'{}' * 40000, b'{"status":"completed","status":"failed"}',
                    b'[' * 17 + b'0' + b']' * 17, b'\xff',
                    encoded({**response(), 'usage': {'output_tokens': True}}),
                    encoded({**response(), 'usage': {'output_tokens': 100000}})):
            with self.subTest(raw=raw[:80]), self.assertRaises(ValueError):
                protocol.validate_reply(profile(b'weights'), raw)
