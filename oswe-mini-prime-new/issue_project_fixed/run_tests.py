"""
Simple test runner for the fixed project.
Runs tests defined in `tests/test_main.py`.
"""
from tests.test_main import (
    test_default_parameter_behavior,
    test_multiple_instances_independence,
    test_custom_parameter_handling,
)


def run():
    tests = [
        ("Default parameter behavior", test_default_parameter_behavior),
        ("Multiple instances independence", test_multiple_instances_independence),
        ("Custom parameter handling", test_custom_parameter_handling),
    ]

    passed = 0
    failed = 0

    for name, fn in tests:
        try:
            fn()
            print(f"✓ {name} - PASSED")
            passed += 1
        except AssertionError as e:
            print(f"✗ {name} - FAILED")
            print(f"  {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")


if __name__ == "__main__":
    run()
