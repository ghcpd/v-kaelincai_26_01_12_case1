"""
Unittest version of tests - Alternative to pytest
This uses Python's built-in unittest framework instead of pytest
"""

import sys
import os
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from main import FakeUserAgent


class TestFakeUserAgent(unittest.TestCase):
    """Test cases for fixed version - Issue #353"""

    def test_instances_have_independent_lists(self):
        """
        Test that instances have independent list objects.
        """
        ua1 = FakeUserAgent()
        original_browsers = ua1.browsers.copy()
        
        ua1.browsers.append("custom_browser")
        ua2 = FakeUserAgent()
        
        self.assertEqual(
            ua2.browsers,
            original_browsers,
            f"Expected {original_browsers}, but got {ua2.browsers}"
        )

    def test_multiple_instances_isolation(self):
        """
        Test that multiple instances are properly isolated.
        """
        ua1 = FakeUserAgent()
        ua2 = FakeUserAgent()
        ua3 = FakeUserAgent()
        
        expected_default = ["chrome", "edge", "firefox", "safari"]
        
        ua1.browsers.append("opera")
        
        self.assertEqual(
            ua2.browsers,
            expected_default,
            f"ua2 was affected by ua1's modification: {ua2.browsers}"
        )
        self.assertEqual(
            ua3.browsers,
            expected_default,
            f"ua3 was affected by ua1's modification: {ua3.browsers}"
        )
        
        self.assertNotEqual(
            id(ua1.browsers),
            id(ua2.browsers),
            "ua1 and ua2 should not share the same browsers list object"
        )
        self.assertNotEqual(
            id(ua2.browsers),
            id(ua3.browsers),
            "ua2 and ua3 should not share the same browsers list object"
        )

    def test_default_argument_creates_new_objects(self):
        """
        Test that each instance gets a new list object.
        """
        ua1 = FakeUserAgent()
        ua2 = FakeUserAgent()
        
        self.assertNotEqual(
            id(ua1.browsers),
            id(ua2.browsers),
            f"Instances should not share the same browsers list object"
        )

    def test_custom_browsers_parameter(self):
        """
        Test that custom browsers parameter works correctly.
        """
        custom_browsers = ["custom1", "custom2"]
        ua1 = FakeUserAgent(browsers=custom_browsers)
        ua2 = FakeUserAgent()
        
        self.assertEqual(ua1.browsers, custom_browsers)
        self.assertEqual(ua2.browsers, ["chrome", "edge", "firefox", "safari"])
        
        ua1.browsers.append("custom3")
        self.assertEqual(len(ua2.browsers), 4)

    def test_custom_os_parameter(self):
        """
        Test that custom OS parameter works correctly.
        """
        custom_os = ["android", "ios"]
        ua1 = FakeUserAgent(os=custom_os)
        ua2 = FakeUserAgent()
        
        self.assertEqual(ua1.os, custom_os)
        self.assertEqual(ua2.os, ["windows", "macos", "linux"])
        
        ua1.os.append("freebsd")
        self.assertEqual(len(ua2.os), 3)

    def test_both_custom_parameters(self):
        """
        Test providing both custom browsers and OS parameters.
        """
        custom_browsers = ["ie"]
        custom_os = ["dos"]
        
        ua = FakeUserAgent(browsers=custom_browsers, os=custom_os)
        
        self.assertEqual(ua.browsers, custom_browsers)
        self.assertEqual(ua.os, custom_os)
        
        ua.browsers.append("netscape")
        ua2 = FakeUserAgent()
        self.assertEqual(ua2.browsers, ["chrome", "edge", "firefox", "safari"])


if __name__ == "__main__":
    # Run tests with verbose output
    unittest.main(verbosity=2)
