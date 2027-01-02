"""Native descriptor rejection and synthetic observation branches; no Ollama."""
import os
import sys
import time
import unittest
from unittest.mock import patch

from backend import lean_local_network_namespace as network
from tests.test_lean_local_artifact import profile


class NetworkNamespaceTests(unittest.TestCase):
    def observe(self, host, target, **kwargs):
        result = network.observe_network_namespace(
            profile(b"weights"), pid=os.getpid(), host_netns_fd=host,
            runtime_netns_fd=target, **kwargs)
        for flag in ("offline_verified", "available", "execution_allowed",
                     "model_called", "external_transfer_allowed", "certificate"):
            self.assertIs(result[flag], False, flag)
        if result["status"] == "blocked":
            self.assertFalse(result["network_namespace_snapshot_observed"])
            self.assertIsNone(result["network_namespace_identity"])
        return result

    def test_invalid_descriptor_and_platform(self):
        self.assertEqual(self.observe(-1, 0)["error"], "namespace_descriptor_required")
        self.assertEqual(self.observe(True, 0)["error"], "namespace_descriptor_required")
        with patch.object(network.identity, "supported", return_value=False):
            self.assertEqual(self.observe(0, 0)["error"], "namespace_platform_unsupported")

    def test_deadline_before_io(self):
        if not network.identity.supported():
            self.assertEqual(self.observe(0, 0)["error"], "namespace_platform_unsupported")
            return
        with patch.object(network.os, "dup") as duplicate:
            for deadline in (False, float("nan"), float("inf"), 10**400):
                self.assertEqual(self.observe(0, 0, outer_deadline=deadline)["error"],
                                 "invalid_deadline")
            self.assertEqual(self.observe(0, 0, outer_deadline=time.monotonic()-1)["error"],
                             "namespace_snapshot_timeout")
            duplicate.assert_not_called()

    def test_native_same_namespace_and_wrong_type(self):
        if not network.identity.supported():
            self.assertEqual(self.observe(0, 0)["error"], "namespace_platform_unsupported")
            return
        net = os.open("/proc/self/ns/net", os.O_RDONLY)
        mount = os.open("/proc/self/ns/mnt", os.O_RDONLY)
        try:
            self.assertEqual(self.observe(net, net)["error"], "namespace_not_separate")
            self.assertEqual(self.observe(mount, net)["error"], "namespace_descriptor_invalid")
            self.assertEqual(self.observe(net, mount)["error"], "namespace_descriptor_invalid")
            os.fstat(net)
            os.fstat(mount)
        finally:
            os.close(mount)
            os.close(net)

    def test_synthetic_distinct_namespace_samples(self):
        if not network.identity.supported():
            self.assertEqual(self.observe(0, 0)["error"], "namespace_platform_unsupported")
            return
        net = os.open("/proc/self/ns/net", os.O_RDONLY)
        try:
            host, target = (1, 10), (1, 20)
            # Only the namespace identities are synthetic; the procfs and
            # pidfd paths are real. No native separate-namespace claim.
            for keys, expected in (
                ([host, target, target, target], "network_namespace_snapshot_observed"),
                ([host, target, target, host], "blocked"),
                ([host, target, host], "blocked"),
            ):
                with self.subTest(keys=keys), patch.object(network, "_namespace_key",
                                                          side_effect=keys):
                    result = self.observe(net, net)
                    self.assertEqual(result["status"], expected)
                    if expected == "blocked":
                        self.assertEqual(result["error"], "namespace_process_mismatch")
                    else:
                        self.assertEqual(result["network_namespace_identity"], target)
        finally:
            os.close(net)
