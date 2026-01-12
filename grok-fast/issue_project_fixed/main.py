"""
Fixed Version - Issue #353
Demonstrates the correct implementation without mutable default arguments
"""

class FakeUserAgent:
    """Fixed version - Uses None as defaults and creates new lists in __init__"""
    def __init__(
        self,
        browsers: list[str] | None = None,
        os: list[str] | None = None,
    ):
        # Fix: Use None as default and create new lists if None is passed
        if browsers is None:
            browsers = ["chrome", "edge", "firefox", "safari"]
        if os is None:
            os = ["windows", "macos", "linux"]

        self.browsers = browsers
        self.os = os


# Test code
if __name__ == "__main__":
    print("="*70)
    print("Testing Fixed Version")
    print("="*70)

    print("\n[Step 1] Create first instance ua1:")
    ua1 = FakeUserAgent()
    print(f"  ua1.browsers = {ua1.browsers}")

    print("\n[Step 2] Modify ua1.browsers, add 'opera':")
    ua1.browsers.append("opera")
    print(f"  ua1.browsers = {ua1.browsers}")

    print("\n[Step 3] Create second instance ua2:")
    ua2 = FakeUserAgent()
    print(f"  ua2.browsers = {ua2.browsers}")

    print("\n" + "="*70)
    if "opera" in ua2.browsers:
        print("BUG Still Present: ua2 was affected!")
    else:
        print("SUCCESS: ua2 was NOT affected by ua1's modification")
    print("="*70)

    # Verify object IDs
    print("\n[Verification] Object ID check:")
    ua3 = FakeUserAgent()
    ua4 = FakeUserAgent()
    print(f"  id(ua3.browsers) = {id(ua3.browsers)}")
    print(f"  id(ua4.browsers) = {id(ua4.browsers)}")
    print(f"  Same object: {id(ua3.browsers) == id(ua4.browsers)}")