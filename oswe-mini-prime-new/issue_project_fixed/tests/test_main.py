"""
Tests for the fixed FakeUserAgent implementation.

Includes tests for:
- Default parameter behavior (instances should not share default lists)
- Multiple instances independence and object identity
- Custom parameter handling (when caller provides a list)
"""
from __future__ import annotations

from main import FakeUserAgent


def test_default_parameter_behavior():
    ua1 = FakeUserAgent()
    original = ua1.browsers.copy()

    # Modify ua1's browsers
    ua1.browsers.append("custom_browser")

    # New instance should not see the modification
    ua2 = FakeUserAgent()
    assert ua2.browsers == original, "New instance was affected by previous modification"


def test_multiple_instances_independence():
    ua1 = FakeUserAgent()
    ua2 = FakeUserAgent()
    ua3 = FakeUserAgent()

    expected_default = ["chrome", "edge", "firefox", "safari"]

    ua1.browsers.append("opera")

    # Should not affect ua2 and ua3
    assert ua2.browsers == expected_default, f"ua2 was affected: {ua2.browsers}"
    assert ua3.browsers == expected_default, f"ua3 was affected: {ua3.browsers}"

    # Ensure they are different objects
    assert id(ua1.browsers) != id(ua2.browsers), "ua1 and ua2 share the same object"
    assert id(ua2.browsers) != id(ua3.browsers), "ua2 and ua3 share the same object"


def test_custom_parameter_handling():
    custom_list = ["custom1", "custom2"]
    ua = FakeUserAgent(browsers=custom_list)

    # The instance should use the provided list object (maintains behavior)
    assert ua.browsers is custom_list, "Provided list should be used as-is"

    # Modifying the provided list will reflect in the instance (expected behavior)
    custom_list.append("new_item")
    assert "new_item" in ua.browsers
