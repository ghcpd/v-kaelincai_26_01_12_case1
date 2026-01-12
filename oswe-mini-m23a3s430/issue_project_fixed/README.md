# issue_project_fixed

This is the fixed version addressing Issue #353 (mutable default argument bug).

What was fixed
- The original `FakeUserAgent` used mutable lists as default arguments in
  `__init__`. That caused all instances to share the same list object.
- The fix replaces mutable defaults with `None` and constructs fresh lists
  inside `__init__`, ensuring each instance is isolated.

How to run
- From this directory run:

  ```bash
  python run_tests.py
  ```

- You can also run the tests with `pytest` for more detailed reporting:

  ```bash
  pytest -q
  ```

Files included
- `main.py` - fixed implementation
- `tests/test_main.py` - unit tests (covers default behaviour, instance
  independence, and custom parameter handling)
- `run_tests.py` - small test runner
- `requirements.txt` - same dependency list as the original case

Notes
- The original buggy project is intentionally not included here.
- The fix follows Python best practices and is documented in `main.py`.
