"""
Test cases for fixed version - Issue #353
These tests verify that the mutable default argument bug is fixed
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from main import FakeUserAgent


def test_instances_have_independent_lists():
    """
    Test that instances have independent list objects.
    This test SHOULD PASS with the fixed version.
    """
    ua1 = FakeUserAgent()
    original_browsers = ua1.browsers.copy()

    # Modify ua1's browsers
    ua1.browsers.append("custom_browser")

    # Create a new instance
    ua2 = FakeUserAgent()

    # ua2 should have the original default list
    assert ua2.browsers == original_browsers, \
        f"Expected {original_browsers}, but got {ua2.browsers}"


def test_multiple_instances_isolation():
    """
    Test that multiple instances are properly isolated.
    This test SHOULD PASS with the fixed version.
    """
    # Create three instances
    ua1 = FakeUserAgent()
    ua2 = FakeUserAgent()
    ua3 = FakeUserAgent()

    expected_default = ["chrome", "edge", "firefox", "safari"]

    # Modify ua1
    ua1.browsers.append("opera")

    # ua2 and ua3 should be unaffected
    assert ua2.browsers == expected_default, \
        f"ua2 was affected by ua1's modification: {ua2.browsers}"
    assert ua3.browsers == expected_default, \
        f"ua3 was affected by ua1's modification: {ua3.browsers}"


def test_custom_parameters_work():
    """
    Test that custom parameters still work correctly.
    """
    custom_browsers = ["firefox", "chrome"]
    custom_os = ["linux", "macos"]

    ua = FakeUserAgent(browsers=custom_browsers, os=custom_os)

    assert ua.browsers == custom_browsers, \
        f"Expected {custom_browsers}, but got {ua.browsers}"
    assert ua.os == custom_os, \
        f"Expected {custom_os}, but got {ua.os}"


def test_default_behavior():
    """
    Test that default behavior works when no parameters are provided.
    """
    ua = FakeUserAgent()

    expected_browsers = ["chrome", "edge", "firefox", "safari"]
    expected_os = ["windows", "macos", "linux"]

    assert ua.browsers == expected_browsers, \
        f"Expected {expected_browsers}, but got {ua.browsers}"
    assert ua.os == expected_os, \
        f"Expected {expected_os}, but got {ua.os}"


if __name__ == "__main__":
    # Run tests manually
    try:
        test_instances_have_independent_lists()
        print("✓ test_instances_have_independent_lists passed")

        test_multiple_instances_isolation()
        print("✓ test_multiple_instances_isolation passed")

        test_custom_parameters_work()
        print("✓ test_custom_parameters_work passed")

        test_default_behavior()
        print("✓ test_default_behavior passed")

        print("\nAll tests passed! 🎉")

    except AssertionError as e:
        print(f"❌ Test failed: {e}")
        sys.exit(1)