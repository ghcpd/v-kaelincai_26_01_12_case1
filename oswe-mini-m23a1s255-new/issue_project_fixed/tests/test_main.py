"""Tests for the fixed implementation in `main.py`.

Covers:
- default parameter behavior
- instance independence (no shared mutable defaults)
- custom parameter handling
"""
import os
import sys

# allow running the tests directly (when cwd is the package root)
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from main import FakeUserAgent


def test_default_parameter_behavior():
    ua = FakeUserAgent()
    assert ua.browsers == ["chrome", "edge", "firefox", "safari"]
    assert ua.os == ["windows", "macos", "linux"]


def test_instances_are_independent():
    ua1 = FakeUserAgent()
    ua2 = FakeUserAgent()

    ua1.browsers.append("opera")

    # ua2 must be unaffected
    assert ua2.browsers == ["chrome", "edge", "firefox", "safari"]
    assert id(ua1.browsers) != id(ua2.browsers)


def test_multiple_instances_independence():
    # three instances should not share the same list object
    ua1 = FakeUserAgent()
    ua2 = FakeUserAgent()
    ua3 = FakeUserAgent()

    ua2.browsers.remove("firefox")

    assert ua1.browsers == ["chrome", "edge", "firefox", "safari"]
    assert ua3.browsers == ["chrome", "edge", "firefox", "safari"]
    assert id(ua1.browsers) != id(ua2.browsers)
    assert id(ua2.browsers) != id(ua3.browsers)


def test_custom_browsers_parameter():
    custom = ["custom1", "custom2"]
    ua = FakeUserAgent(browsers=custom)

    # instance should reflect provided value
    assert ua.browsers == custom

    # default instances remain unaffected
    ua_default = FakeUserAgent()
    assert ua_default.browsers == ["chrome", "edge", "firefox", "safari"]

    # mutating the instance list should not affect other instances
    ua.browsers.append("custom3")
    assert ua_default.browsers == ["chrome", "edge", "firefox", "safari"]
