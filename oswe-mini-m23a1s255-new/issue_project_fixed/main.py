"""
Fixed implementation for Issue #353 — mutable default argument

This module provides a FakeUserAgent class that avoids using mutable
objects as default argument values. Instead of writing

    def __init__(self, browsers=[]):
        ...

we use None as the default and allocate a new list per-instance.

The behavior and public API are kept compatible with the original
(but buggy) implementation.
"""
from __future__ import annotations

from typing import Iterable, List, Optional

# module-level immutable defaults (tuples) to make intent explicit
DEFAULT_BROWSERS = ("chrome", "edge", "firefox", "safari")
DEFAULT_OS = ("windows", "macos", "linux")


class FakeUserAgent:
    """Fixed FakeUserAgent that does not share mutable defaults between instances.

    Key points:
    - Accepts optional iterables for `browsers` and `os`.
    - If no value is provided, a fresh list is created for each instance.
    - If the caller provides an iterable, a shallow copy is taken so the
      instance owns its list (prevents accidental external mutation).

    This fixes the classic "mutable default argument" bug where a
    default list is shared across instances.
    """

    def __init__(self, browsers: Optional[Iterable[str]] = None, os: Optional[Iterable[str]] = None) -> None:
        # Use None as the default and create a new list per-instance.
        if browsers is None:
            self.browsers: List[str] = list(DEFAULT_BROWSERS)
        else:
            # Copy the provided iterable to avoid aliasing caller-owned lists
            self.browsers = list(browsers)

        if os is None:
            self.os: List[str] = list(DEFAULT_OS)
        else:
            self.os = list(os)

    def __repr__(self) -> str:  # small convenience for debugging/demo
        return f"FakeUserAgent(browsers={self.browsers!r}, os={self.os!r})"


# Demonstration when executed directly
if __name__ == "__main__":
    print("=" * 70)
    print("Demonstration: fixed FakeUserAgent")
    print("=" * 70)

    ua1 = FakeUserAgent()
    ua1.browsers.append("opera")

    ua2 = FakeUserAgent()

    print(f"ua1.browsers = {ua1.browsers}")
    print(f"ua2.browsers = {ua2.browsers}")
    print("Instances are independent: ", id(ua1.browsers) != id(ua2.browsers))
