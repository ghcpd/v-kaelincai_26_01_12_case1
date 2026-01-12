"""
Test runner script for the fixed FakeUserAgent implementation
Runs all tests in tests/test_main.py
"""

import subprocess
import sys

def run_tests():
    """Run the test suite."""
    print("="*70)
    print("Running FakeUserAgent Fixed Version Tests")
    print("="*70)
    print()
    
    # Run tests directly (more reliable than pytest with type hints)
    result = subprocess.run(
        [sys.executable, "tests/test_main.py"],
        cwd=".",
    )
    return result.returncode

if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
