"""
Simple test runner for the fixed project
"""

import importlib.util


def run_test_file(path: str, name: str) -> bool:
    print("\n" + "=" * 70)
    print(f"Running: {name}")
    print("=" * 70)

    spec = importlib.util.spec_from_file_location("test_module", path)
    test_module = importlib.util.module_from_spec(spec)

    try:
        # Execute the test module to load test functions into the module namespace
        spec.loader.exec_module(test_module)  # type: ignore

        # Discover and run functions named test_*
        tests = [getattr(test_module, name) for name in dir(test_module) if name.startswith("test_")]
        failed = 0
        passed = 0

        for test_func in tests:
            try:
                test_func()
                print(f"✓ {test_func.__name__} - PASSED")
                passed += 1
            except AssertionError as e:
                print(f"✗ {test_func.__name__} - FAILED")
                print(f"  AssertionError: {e}\n")
                failed += 1
            except Exception as e:  # pragma: no cover - unexpected errors
                print(f"✗ {test_func.__name__} - ERROR")
                print(f"  Exception: {e}\n")
                failed += 1

        print(f"\nResults: {passed} passed, {failed} failed")
        return failed == 0
    except Exception as exc:  # pragma: no cover - simple runner
        print(f"Exception while running tests: {exc}")
        return False


def main() -> None:
    print("\nFixed project test runner")

    success = run_test_file("tests/test_main.py", "Fixed project tests")

    print("\nSummary:")
    if success:
        print("✅ Fixed project tests executed (expected: pass)")
    else:
        print("❌ Errors occurred while running the fixed tests")


if __name__ == "__main__":
    main()
