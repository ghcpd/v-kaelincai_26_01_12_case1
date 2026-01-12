"""
Fixed Version - Issue #353
Demonstrates the solution to mutable default arguments issue
"""

from typing import Optional

class FakeUserAgent:
    """
    Fixed version - Resolves mutable default argument bug by using None
    as the default and creating new list objects inside __init__.
    
    The mutable default argument anti-pattern was causing all instances
    that used default parameters to share the same list objects, leading
    to unexpected cross-instance state sharing.
    """
    
    def __init__(
        self,
        browsers: Optional[list] = None,
        os: Optional[list] = None,
    ):
        """
        Initialize FakeUserAgent with proper instance isolation.
        
        Args:
            browsers: List of browser names. If None, uses default list.
                      Each instance gets its own copy of the default list.
            os: List of operating system names. If None, uses default list.
                Each instance gets its own copy of the default list.
        
        Implementation detail:
            Using None as default prevents the mutable default argument bug.
            This ensures each instance gets a fresh list object when using
            defaults, preventing unintended state sharing between instances.
        """
        # Create new list objects inside the method if None is passed
        # This ensures each instance has its own independent list
        self.browsers = browsers if browsers is not None else [
            "chrome", "edge", "firefox", "safari"
        ]
        
        self.os = os if os is not None else [
            "windows", "macos", "linux"
        ]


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
    if "opera" not in ua2.browsers:
        print("✓ FIX VERIFIED: ua2 is properly isolated from ua1!")
        print("  'opera' added by ua1 does NOT appear in ua2")
    else:
        print("✗ Problem detected: ua2 was unexpectedly affected!")
    print("="*70)
    
    # Verify object IDs are different
    print("\n[Verification] Object ID check:")
    ua3 = FakeUserAgent()
    ua4 = FakeUserAgent()
    print(f"  id(ua3.browsers) = {id(ua3.browsers)}")
    print(f"  id(ua4.browsers) = {id(ua4.browsers)}")
    print(f"  Different objects: {id(ua3.browsers) != id(ua4.browsers)}")
    
    # Test custom parameters work correctly
    print("\n[Feature Test] Custom parameters:")
    custom_browsers = ["lynx", "w3m"]
    ua5 = FakeUserAgent(browsers=custom_browsers)
    print(f"  ua5.browsers = {ua5.browsers}")
    print(f"  Custom parameter works: {ua5.browsers == custom_browsers}")
