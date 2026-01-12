# Fixed Project - Mutable Default Arguments Bug

## Overview

This project demonstrates the correct implementation of a `FakeUserAgent` class that avoids the mutable default argument bug present in the original buggy version.

## What Was Fixed

The original code had a common Python anti-pattern: using mutable objects (lists) as default parameter values in the `__init__` method. This caused all instances to share the same list objects, leading to unexpected behavior where modifying one instance's list affected other instances.

### The Problem
```python
def __init__(self, browsers: list[str] = ["chrome", "edge", "firefox", "safari"]):
    self.browsers = browsers
```

### The Solution
```python
def __init__(self, browsers: list[str] | None = None):
    if browsers is None:
        browsers = ["chrome", "edge", "firefox", "safari"]
    self.browsers = browsers
```

## How to Run

### Run the Fixed Code
```bash
python main.py
```

This will demonstrate that instances are now properly isolated.

### Run the Tests
```bash
python run_tests.py
```

This will run all test cases to verify the fix works correctly.

## Test Cases

The project includes comprehensive tests that verify:

1. **Instance Independence**: Modifying one instance's list doesn't affect others
2. **Multiple Instance Isolation**: Creating multiple instances maintains isolation
3. **Custom Parameters**: Providing custom lists still works correctly
4. **Default Behavior**: Default values are applied when no parameters are provided

## Files

- `main.py` - The fixed implementation
- `tests/test_main.py` - Test cases for the fixed version
- `run_tests.py` - Test runner script
- `requirements.txt` - Python dependencies
- `README.md` - This documentation

## Verification

After running `python main.py`, you should see:
- ua1 gets modified with 'opera'
- ua2 still has the original default list (without 'opera')
- Object IDs are different for different instances

All tests should pass when running `python run_tests.py`.