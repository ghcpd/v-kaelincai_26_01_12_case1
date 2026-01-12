# issue_project_fixed

Fixed version of the FakeUserAgent class that resolves the mutable default argument bug.

## What was fixed

The original implementation used mutable default arguments for `browsers` and `os`,
which caused all instances created with default parameters to share the same list
object. The fix replaces those defaults with `None` and constructs fresh lists
inside the constructor when parameters are not provided. This ensures instances
are isolated and modifications on one instance do not affect others.

## Files

- `main.py` - Fixed implementation (`FakeUserAgent`) with safe defaults
- `tests/test_main.py` - Unit tests covering default behavior, instance
  independence, and custom parameter handling
- `run_tests.py` - Small test runner to execute the tests
- `requirements.txt` - Copied from original project; includes `pytest` (optional)

## How to run

- Run tests with Python:

  On Windows (PowerShell/CMD):
  ```powershell
  python run_tests.py
  ```

  Or using `pytest` (if installed):
  ```powershell
  pytest -q
  ```

## Notes

- The fixed implementation maintains the same external behavior when callers
  explicitly provide their own lists (the provided list is used as-is).
- When callers rely on defaults, each instance receives a fresh list object.

## Why this is correct

Using `None` as a default avoids sharing mutable objects between function calls
in Python. This is a well-known pattern to prevent unintended shared state.

