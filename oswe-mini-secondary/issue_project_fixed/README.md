# issue_project_fixed - Fixed for Issue #353 ✅

## What was fixed
This project contains a corrected implementation of `FakeUserAgent` that
resolves the mutable default argument bug. The fix uses `None` as the
default for mutable parameters and constructs fresh list objects inside
`__init__`, preventing instances from accidentally sharing state.

## How to run the fixed code

Windows:
```
python main.py
```

Linux / macOS:
```
python main.py
```

## How to run tests

Run the included test runner:

Windows:
```
run.bat
```

Linux / macOS:
```
chmod +x run.sh
./run.sh
```

Or run the test module directly:
```
python tests/test_main.py
```

## Notes
- The implementation intentionally copies provided lists to avoid external
  mutations affecting instance state.
- This fixed project does not include the buggy version; it focuses only on
  the corrected implementation and tests validating the fix.
