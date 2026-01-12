"""
Fixed implementation: FakeUserAgent

This module fixes the mutable-default-argument bug found in the original
case repository. Instead of using mutable lists as default parameter values
we use None and create fresh lists inside __init__ so each instance gets its
own independent lists.
"""

from typing import List, Optional


class FakeUserAgent:
    """Fixed version that avoids mutable default arguments.

    The previous implementation used lists as default parameter values which
    are evaluated once at function definition time. That caused all instances
    created without explicit parameters to share the same list objects.

    Here we use None as the default and construct new lists inside __init__,
    guaranteeing each instance has independent state.
    """

    def __init__(
        self,
        browsers: Optional[List[str]] = None,
        os: Optional[List[str]] = None,
    ) -> None:
        # Use fresh lists when callers do not provide explicit values.
        self.browsers = (
            browsers if browsers is not None else ["chrome", "edge", "firefox", "safari"]
        )
        self.os = os if os is not None else ["windows", "macos", "linux"]


# Quick manual demonstration when run directly
if __name__ == "__main__":
    print("Fixed FakeUserAgent demo")
    a = FakeUserAgent()
    b = FakeUserAgent()
    print("a.browsers:", a.browsers)
    print("b.browsers:", b.browsers)
    a.browsers.append("opera")
    print("After modifying a.browsers:")
    print("a.browsers:", a.browsers)
    print("b.browsers:", b.browsers)
