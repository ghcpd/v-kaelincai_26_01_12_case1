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
    
    When using default parameters, each instance should receive
    its own fresh list object, not a shared one.
    """
    ua1 = FakeUserAgent()
    original_browsers = ua1.browsers.copy()
    
    # Modify ua1's browsers
    ua1.browsers.append("custom_browser")
    
    # Create a new instance
    ua2 = FakeUserAgent()
    
    # ua2 should have the original default list, unaffected by ua1's changes
    assert ua2.browsers == original_browsers, \
        f"Expected {original_browsers}, but got {ua2.browsers}. " \
        f"New instance was affected by previous instance modification!"


def test_multiple_instances_isolation():
    """
    Test that multiple instances are properly isolated.
    
    Creating multiple instances and modifying one should not affect the others.
    This is the core test for the mutable default argument fix.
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
    
    # Verify they are NOT the same object
    assert id(ua1.browsers) != id(ua2.browsers), \
        "ua1 and ua2 should not share the same browsers list object"
    assert id(ua2.browsers) != id(ua3.browsers), \
        "ua2 and ua3 should not share the same browsers list object"


def test_default_argument_creates_new_objects():
    """
    Test that each instance gets a new list object for default parameters.
    
    By examining object IDs, we verify that different instances don't
    share the same list object in memory.
    """
    ua1 = FakeUserAgent()
    ua2 = FakeUserAgent()
    
    # Different instances should have different list objects
    assert id(ua1.browsers) != id(ua2.browsers), \
        f"Instances should not share the same browsers list object. " \
        f"id(ua1.browsers)={id(ua1.browsers)}, id(ua2.browsers)={id(ua2.browsers)}"
    
    # Also verify for OS lists
    assert id(ua1.os) != id(ua2.os), \
        "Instances should not share the same os list object"


def test_custom_browsers_parameter():
    """
    Test that custom browsers parameter works correctly.
    
    Users should be able to provide custom browser lists without affecting
    the default behavior for other instances.
    """
    custom_browsers = ["custom1", "custom2"]
    ua1 = FakeUserAgent(browsers=custom_browsers)
    ua2 = FakeUserAgent()
    
    # ua1 should use custom browsers
    assert ua1.browsers == custom_browsers, \
        f"Expected {custom_browsers}, but got {ua1.browsers}"
    
    # ua2 should use default browsers
    assert ua2.browsers == ["chrome", "edge", "firefox", "safari"], \
        f"ua2 should have default browsers, but got {ua2.browsers}"
    
    # Modifying ua1 should not affect ua2
    ua1.browsers.append("custom3")
    assert len(ua2.browsers) == 4, \
        f"ua2 should still have 4 browsers, but has {len(ua2.browsers)}"


def test_custom_os_parameter():
    """
    Test that custom OS parameter works correctly.
    
    Similar to browsers, users should be able to provide custom OS lists.
    """
    custom_os = ["android", "ios"]
    ua1 = FakeUserAgent(os=custom_os)
    ua2 = FakeUserAgent()
    
    # ua1 should use custom OS
    assert ua1.os == custom_os, \
        f"Expected {custom_os}, but got {ua1.os}"
    
    # ua2 should use default OS
    assert ua2.os == ["windows", "macos", "linux"], \
        f"ua2 should have default OS, but got {ua2.os}"
    
    # Modifying ua1 should not affect ua2
    ua1.os.append("freebsd")
    assert len(ua2.os) == 3, \
        f"ua2 should still have 3 OS entries, but has {len(ua2.os)}"


def test_both_custom_parameters():
    """
    Test providing both custom browsers and OS parameters.
    
    Ensures the fix works when both parameters are customized.
    """
    custom_browsers = ["ie"]
    custom_os = ["dos"]
    
    ua = FakeUserAgent(browsers=custom_browsers, os=custom_os)
    
    assert ua.browsers == custom_browsers
    assert ua.os == custom_os
    
    # Modifying should work without affecting defaults
    ua.browsers.append("netscape")
    ua2 = FakeUserAgent()
    assert ua2.browsers == ["chrome", "edge", "firefox", "safari"]


if __name__ == "__main__":
    print("Running tests for fixed version...")
    print("These tests are EXPECTED to PASS\n")
    
    tests = [
        ("Test 1: Instances have independent lists", test_instances_have_independent_lists),
        ("Test 2: Multiple instances isolation", test_multiple_instances_isolation),
        ("Test 3: Default argument creates new objects", test_default_argument_creates_new_objects),
        ("Test 4: Custom browsers parameter", test_custom_browsers_parameter),
        ("Test 5: Custom OS parameter", test_custom_os_parameter),
        ("Test 6: Both custom parameters", test_both_custom_parameters),
    ]
    
    failed = 0
    passed = 0
    
    for test_name, test_func in tests:
        try:
            test_func()
            print(f"✓ {test_name} - PASSED (expected)")
            passed += 1
        except AssertionError as e:
            print(f"✗ {test_name} - FAILED (unexpected)")
            print(f"  Error: {str(e)}\n")
            failed += 1
    
    print(f"\nResults: {passed} passed, {failed} failed")
    if failed == 0:
        print("✓ All tests passed - Fix verified!")
    else:
        print("✗ Some tests failed - Issue not resolved")
