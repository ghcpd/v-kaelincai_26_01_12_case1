"""
Tests for the fixed implementation in `main.py`.
Covers default behavior, instance independence, and custom parameter handling.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from main import FakeUserAgent


def test_default_parameter_behavior():
    # Ensure new instances start with default browsers and are independent
    ua1 = FakeUserAgent()
    original = ua1.browsers.copy()

    ua1.browsers.append("custom_browser")
    ua2 = FakeUserAgent()

    assert ua2.browsers == original, f"Expected {original}, got {ua2.browsers}"


def test_instance_independence_and_identity():
    ua1 = FakeUserAgent()
    ua2 = FakeUserAgent()
    ua3 = FakeUserAgent()

    assert ua1.browsers == ua2.browsers == ua3.browsers == ["chrome", "edge", "firefox", "safari"]

    # Modify ua1 and verify ua2 and ua3 are unaffected
    ua1.browsers.append("opera")
    assert ua2.browsers == ["chrome", "edge", "firefox", "safari"]
    assert ua3.browsers == ["chrome", "edge", "firefox", "safari"]

    # Ensure they do not share the same object
    assert id(ua1.browsers) != id(ua2.browsers)
    assert id(ua2.browsers) != id(ua3.browsers)


def test_custom_parameter_handling():
    custom = ["one", "two"]
    ua_custom = FakeUserAgent(browsers=custom)
    ua_default = FakeUserAgent()

    # ua_custom should use the provided values at creation time
    assert ua_custom.browsers == custom

    # Modifying ua_custom should not affect ua_default
    ua_custom.browsers.append("three")
    assert ua_default.browsers == ["chrome", "edge", "firefox", "safari"]

    # Modifying the original 'custom' list after creating the instance
    # should not alter the instance's list (we copy provided lists)
    custom.append("external_change")
    assert "external_change" not in ua_custom.browsers


if __name__ == "__main__":
    print("Running tests for fixed version... (expected to PASS)")
    tests = [
        ("Default behavior", test_default_parameter_behavior),
        ("Instance independence", test_instance_independence_and_identity),
        ("Custom parameter handling", test_custom_parameter_handling),
    ]

    failed = 0
    for name, func in tests:
        try:
            func()
            print(f"✓ {name} - PASSED")
        except AssertionError as e:
            failed += 1
            print(f"✗ {name} - FAILED: {e}")

    if failed:
        raise SystemExit(1)
