"""
Fixed implementation for FakeUserAgent

Fixes the mutable default argument bug by using None as the default and
creating fresh lists inside the constructor when no custom lists are provided.

This maintains the original behavior but ensures instance isolation when using
default parameters.
"""
from __future__ import annotations

from typing import List, Optional


class FakeUserAgent:
    """Fixed version - avoids mutable default arguments.

    Notes:
    - If callers provide a custom list for `browsers` or `os`, it is used as
      provided (same object). If they do not provide a value, a fresh list is
      created for each instance.
    """

    def __init__(
        self,
        browsers: Optional[List[str]] = None,
        os: Optional[List[str]] = None,
    ) -> None:
        # Use None as the default sentinel and create a new list for each
        # instance when the parameter is not provided. This prevents sharing
        # the same list across instances which is the root cause of the bug.
        if browsers is None:
            self.browsers = ["chrome", "edge", "firefox", "safari"]
        else:
            self.browsers = browsers

        if os is None:
            self.os = ["windows", "macos", "linux"]
        else:
            self.os = os


if __name__ == "__main__":
    print("=" * 70)
    print("Testing Fixed Version")
    print("=" * 70)

    ua1 = FakeUserAgent()
    print("ua1.browsers before change:", ua1.browsers)

    ua1.browsers.append("opera")
    print("ua1.browsers after change:", ua1.browsers)

    ua2 = FakeUserAgent()
    print("ua2.browsers (should NOT include 'opera'):", ua2.browsers)

    # Demonstrate custom parameter handling
    custom = ["special-browser"]
    ua_custom = FakeUserAgent(browsers=custom)
    print("ua_custom.browsers (should be the same object as custom):", ua_custom.browsers)
    print("Same object check:", id(custom) == id(ua_custom.browsers))
