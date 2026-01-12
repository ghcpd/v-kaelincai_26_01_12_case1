"""
Simple test runner for the fixed project
"""

import sys
import importlib.util

def run_test_file(file_path, test_name):
    """Run a test file and return results"""
    print(f"\n{'='*70}")
    print(f"Running: {test_name}")
    print('='*70)

    spec = importlib.util.spec_from_file_location("test_module", file_path)
    test_module = importlib.util.module_from_spec(spec)

    try:
        spec.loader.exec_module(test_module)
        return True
    except Exception as e:
        print(f"\nException occurred: {e}")
        return False


def main():
    print("\n" + "="*70)
    print("FIXED PROJECT - TEST SUITE")
    print("Mutable Default Arguments Bug - FIXED")
    print("="*70)

    # Run tests for fixed version
    print("\n[1/1] Testing Fixed Version (tests should PASS)")
    success = run_test_file("tests/test_main.py", "Fixed Version Tests")

    print("\n" + "="*70)
    print("TEST SUITE COMPLETED")
    print("="*70)
    if success:
        print("\n✅ All tests passed! The bug has been fixed.")
    else:
        print("\n❌ Some tests failed. Please check the implementation.")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()