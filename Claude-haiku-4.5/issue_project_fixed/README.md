# FakeUserAgent - Fixed Version

## Issue Summary

**Issue #353**: Mutable defaults should be replaced with `None`s

This project contains the **fixed version** of the FakeUserAgent class that resolves a critical bug related to Python's mutable default arguments.

## The Problem (Original Bug)

In Python, default parameter values are evaluated only once when the function is defined, not each time it's called. This means if you use a mutable object (like a list) as a default parameter, all function calls that don't provide that parameter will **share the same object**.

### Example of the Bug

```python
# Buggy version:
class FakeUserAgent:
    def __init__(self, browsers=["chrome", "edge"]):  # ❌ Mutable default!
        self.browsers = browsers

# Problem demonstration:
ua1 = FakeUserAgent()
ua1.browsers.append("opera")

ua2 = FakeUserAgent()
print(ua2.browsers)
# Output: ['chrome', 'edge', 'opera']  ← Unexpected! 'opera' was added by ua1!
```

## The Solution

Replace mutable default arguments with `None`, then create new objects inside the method:

```python
# Fixed version:
class FakeUserAgent:
    def __init__(self, browsers=None):  # ✅ Use None (immutable)
        # Create new list each time the method is called
        self.browsers = browsers if browsers is not None else ["chrome", "edge"]

# Now it works correctly:
ua1 = FakeUserAgent()
ua1.browsers.append("opera")

ua2 = FakeUserAgent()
print(ua2.browsers)
# Output: ['chrome', 'edge']  ← Correct! ua2 is isolated from ua1
```

## Why This Fix Works

1. **`None` is immutable**: Safe to use as a default value without side effects
2. **Fresh objects per call**: Each function call creates a new list object inside the method
3. **Proper isolation**: Instances don't share state through default parameters
4. **Backward compatible**: Custom parameters still work exactly as before

## Project Structure

```
issue_project_fixed/
├── README.md              # This file
├── requirements.txt       # Python dependencies (empty for this project)
├── main.py                # The fixed FakeUserAgent implementation
├── tests/
│   ├── __init__.py
│   └── test_main.py       # Comprehensive test suite
└── run_tests.py           # Test runner script
```

## Files Description

### main.py
Contains the corrected `FakeUserAgent` class with:
- Properly initialized default parameters using `None`
- Fresh list creation for each instance
- Full documentation explaining the fix
- Example test code demonstrating the fix

### tests/test_main.py
Comprehensive test suite with 6 test cases:

1. **test_instances_have_independent_lists** - Verifies instances don't share default lists
2. **test_multiple_instances_isolation** - Tests multiple instances remain isolated
3. **test_default_argument_creates_new_objects** - Checks object IDs are different
4. **test_custom_browsers_parameter** - Verifies custom browser lists work correctly
5. **test_custom_os_parameter** - Verifies custom OS lists work correctly
6. **test_both_custom_parameters** - Tests providing both custom parameters

All tests should **PASS** with this fixed implementation.

## Installation & Running

### Prerequisites
- Python 3.9 or higher (uses type hints with `|` union syntax)

### Run the Fixed Code

Execute the main script to see the fix in action:

**Windows:**
```bash
python main.py
```

**Linux/Mac:**
```bash
python3 main.py
```

### Run the Tests

Run the comprehensive test suite:

**Windows:**
```bash
python -m pytest tests/test_main.py -v
```

Or directly with Python:
```bash
python tests/test_main.py
```

**Linux/Mac:**
```bash
python3 -m pytest tests/test_main.py -v
```

Or directly with Python:
```bash
python3 tests/test_main.py
```

### Using run_tests.py

A convenience script is provided:

**Windows:**
```bash
python run_tests.py
```

**Linux/Mac:**
```bash
python3 run_tests.py
```

## Test Results

Expected output when running tests:
```
Running tests for fixed version...
These tests are EXPECTED to PASS

✓ Test 1: Instances have independent lists - PASSED (expected)
✓ Test 2: Multiple instances isolation - PASSED (expected)
✓ Test 3: Default argument creates new objects - PASSED (expected)
✓ Test 4: Custom browsers parameter - PASSED (expected)
✓ Test 5: Custom OS parameter - PASSED (expected)
✓ Test 6: Both custom parameters - PASSED (expected)

Results: 6 passed, 0 failed
✓ All tests passed - Fix verified!
```

## Key Learning Points

### Why This Matters

This is one of the most common Python pitfalls. Understanding mutable default arguments is crucial for writing correct Python code.

### The Anti-Pattern

❌ **Never do this:**
```python
def function(param=[]):
    param.append(1)
    return param

print(function())  # [1]
print(function())  # [1, 1] - Unexpected!
```

### The Correct Pattern

✅ **Do this instead:**
```python
def function(param=None):
    if param is None:
        param = []
    param.append(1)
    return param

print(function())  # [1]
print(function())  # [1] - Correct!
```

## Code Review Checklist

When reviewing Python code, always check for:
- [ ] Mutable default arguments (lists, dicts, sets, custom objects)
- [ ] Proper use of `None` as a sentinel value
- [ ] Tests verifying instance isolation
- [ ] Documentation explaining the design decisions

## References

- **Python Documentation**: [Default Argument Values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)
- **PEP 8 - Style Guide**: Recommendations on default arguments
- **Original GitHub Issue**: [Issue #353](https://github.com/fake-useragent/fake-useragent/issues/353)

## Implementation Details

### Type Hints Used

This project uses modern Python type hints:

```python
def __init__(
    self,
    browsers: list[str] | None = None,  # Union type: list[str] or None
    os: list[str] | None = None,
):
```

- `list[str]`: A list containing strings
- `| None`: Can also be None (union type, Python 3.10+)

### How the Fix Works

```python
# When default is used:
ua = FakeUserAgent()
# Internally: browsers if browsers is not None else ["chrome", "edge", "firefox", "safari"]
# Returns: A NEW list created at this moment

# When custom value is provided:
ua = FakeUserAgent(browsers=["custom"])
# Internally: browsers if browsers is not None else ...
# Returns: The provided custom list

# Each instance gets its own list, no sharing!
```

## Troubleshooting

**Q: Tests fail with `ModuleNotFoundError`**
- Ensure you're running from the project directory
- Check Python path is correct

**Q: TypeError about union types `|`**
- You need Python 3.10 or higher
- Alternatively, use `from typing import Union` and `Union[list[str], None]`

**Q: Tests pass but behavior still seems wrong**
- Verify you're using `main.py`, not the buggy version
- Check that instance modifications don't affect other instances

## About This Fix

This fixed version demonstrates:
✅ Correct understanding of Python's default argument behavior
✅ Best practice for handling mutable defaults
✅ Proper documentation and testing
✅ Real-world applicable solution

The fix is simple but crucial for writing robust Python code!
