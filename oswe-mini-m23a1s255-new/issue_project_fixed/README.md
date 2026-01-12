# issue_project_fixed — Fixed implementation for Issue #353 (Mutable default argument)

What I fixed
- Resolved the mutable-default-argument bug in the original `FakeUserAgent`.
- Each `FakeUserAgent` instance now gets its own lists for `browsers` and `os`.

Key points
- The fix uses `None` as the default for parameters and creates a new list per-instance.
- If the caller provides an iterable, the implementation takes a shallow copy to
  avoid aliasing caller-owned lists.

How to run
- Run the small demo: `python main.py`
- Run tests: `python -m pytest -q` or `python run_tests.py`

What's included
- `main.py` — fixed implementation
- `tests/test_main.py` — unit tests (covers default behavior, instance isolation, custom parameters)
- `requirements.txt` — same dependencies as the original project
- `run_tests.py`, `run.sh`, `run.bat` — convenience runners

Why this change
- Mutable default arguments (like `def f(x=[])`) are evaluated once at function
  definition time which causes the same list to be shared across calls/instances.
- Using `None` and allocating new objects per-call/instance is the recommended fix.

License / notes
- No external code was copied; tests and implementation are original and focused
  on demonstrating/fixing the reported bug.
