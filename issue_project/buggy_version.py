"""
Buggy Version - Issue #353
Demonstrates the problem caused by mutable default arguments
"""

class FakeUserAgent:
    """Buggy version - Uses mutable default arguments"""
    def __init__(
        self,
        browsers: list[str] = ["chrome", "edge", "firefox", "safari"],
        os: list[str] = ["windows", "macos", "linux"],
    ):
        self.browsers = browsers
        self.os = os


# Test code
if __name__ == "__main__":
    print("="*70)
    print("Testing Buggy Version")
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
        print("BUG Confirmed: ua2 was unexpectedly affected!")
        print("  'opera' added by ua1 appears in ua2")
    else:
        print("No problem detected")
    print("="*70)
    
    # Verify object IDs
    print("\n[Verification] Object ID check:")
    ua3 = FakeUserAgent()
    ua4 = FakeUserAgent()
    print(f"  id(ua3.browsers) = {id(ua3.browsers)}")
    print(f"  id(ua4.browsers) = {id(ua4.browsers)}")
    print(f"  Same object: {id(ua3.browsers) == id(ua4.browsers)}")
