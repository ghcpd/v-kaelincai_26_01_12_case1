"""
Fixed Version - Issue #353

This module provides a fixed implementation of FakeUserAgent.
It avoids the mutable default argument trap by using None as
the default and creating fresh lists inside __init__.
"""
from typing import List, Optional


class FakeUserAgent:
    """Fixed implementation that prevents shared mutable defaults.

    Key fix:
    - Use `None` as the default for mutable parameters and create
      a fresh list inside the constructor when `None` is provided.
    - Make shallow copies of provided lists to avoid accidental
      external mutations affecting internal state.
    """

    DEFAULT_BROWSERS: List[str] = ["chrome", "edge", "firefox", "safari"]
    DEFAULT_OS: List[str] = ["windows", "macos", "linux"]

    def __init__(self, browsers: Optional[List[str]] = None, os: Optional[List[str]] = None):
        # If callers do not provide a list (i.e., pass None), create a new
        # list for this instance so instances do not share the same object.
        if browsers is None:
            self.browsers = self.DEFAULT_BROWSERS.copy()
        else:
            # Copy provided list to avoid external mutations affecting us
            self.browsers = list(browsers)

        if os is None:
            self.os = self.DEFAULT_OS.copy()
        else:
            self.os = list(os)


# Small demonstration when run directly
if __name__ == "__main__":
    print("=" * 70)
    print("Testing Fixed Version")
    print("=" * 70)

    ua1 = FakeUserAgent()
    print(f"ua1.browsers = {ua1.browsers}")
    ua1.browsers.append("opera")
    print(f"After modifying ua1: ua1.browsers = {ua1.browsers}")

    ua2 = FakeUserAgent()
    print(f"ua2.browsers = {ua2.browsers}")

    print("\nVerification: different objects?", id(ua1.browsers) != id(ua2.browsers))
