"""Windows desktop/CLI use the OS trust store before importing HTTP clients."""
from __future__ import annotations

import unittest
from unittest.mock import Mock, patch

import gdt_tax.system_trust as system_trust


class SystemTrustTests(unittest.TestCase):
    def setUp(self):
        self.previous = system_trust._enabled
        system_trust._enabled = False

    def tearDown(self):
        system_trust._enabled = self.previous

    def test_non_windows_is_unchanged(self):
        with patch.object(system_trust.sys, "platform", "linux"), patch.dict(
                "sys.modules", {"truststore": None}):
            self.assertFalse(system_trust.enable_system_trust())
            self.assertFalse(system_trust._enabled)

    def test_windows_injects_native_store_once(self):
        truststore = Mock()
        with patch.object(system_trust.sys, "platform", "win32"), patch.dict(
                "sys.modules", {"truststore": truststore}):
            self.assertTrue(system_trust.enable_system_trust())
            self.assertTrue(system_trust.enable_system_trust())
        truststore.inject_into_ssl.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
