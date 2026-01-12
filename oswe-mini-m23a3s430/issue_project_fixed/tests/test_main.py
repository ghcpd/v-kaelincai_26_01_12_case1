"""Tests for the fixed FakeUserAgent implementation.

Covers:
- Default parameter behavior
- Instance independence (no shared mutable defaults)
- Custom parameter handling
"""

import sys
import os

# Ensure the package root is on sys.path so we can import main.py
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from main import FakeUserAgent


def test_default_behaviour_has_expected_values():
    ua = FakeUserAgent()
    assert ua.browsers == ["chrome", "edge", "firefox", "safari"]
    assert ua.os == ["windows", "macos", "linux"]


def test_instances_are_independent():
    ua1 = FakeUserAgent()
    ua2 = FakeUserAgent()

    # Modify ua1 and ensure ua2 is unaffected
    ua1.browsers.append("custom_browser")
    assert "custom_browser" not in ua2.browsers

    # Verify object identity is different
    assert id(ua1.browsers) != id(ua2.browsers)


def test_custom_parameters_are_respected_and_isolated():
    custom_browsers = ["mini", "micro"]
    ua = FakeUserAgent(browsers=custom_browsers)

    # The instance should reference the list passed by caller
    assert ua.browsers is custom_browsers

    # Mutating the passed list affects the instance (caller-owned list)
    custom_browsers.append("x")
    assert "x" in ua.browsers

    # But creating a new instance without passing that same list remains unaffected
    other = FakeUserAgent()
    assert "x" not in other.browsers
