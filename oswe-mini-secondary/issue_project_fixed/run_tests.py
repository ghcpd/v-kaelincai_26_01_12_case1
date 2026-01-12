"""
Simple test runner for the fixed project
"""
import importlib.util


def run_test_file(file_path, test_name):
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


if __name__ == "__main__":
    print("Fixed Project Test Runner")
    print("Run tests in: tests/test_main.py")
    success = run_test_file("tests/test_main.py", "Fixed Version Tests")
    if not success:
        raise SystemExit(1)
    print("All fixed-version tests passed!")
