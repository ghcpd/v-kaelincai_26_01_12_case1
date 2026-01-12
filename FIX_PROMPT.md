# Bug Fix Task - Mutable Default Argument Issue

## Task Overview

You are provided with a Python project that contains a known bug related to mutable default arguments. Your task is to analyze the buggy code, understand the root cause, and create a fixed version of the project in a new directory.

## Current Project Structure

```
issue_project/
├── buggy_version.py
├── pyproject.toml
├── requirements.txt
└── src/
    └── fake_useragent/
        ├── __init__.py
        ├── errors.py
        ├── fake.py
        ├── get_version.py
        ├── log.py
        ├── utils.py
        └── data/
```

## Your Mission

1. **Analyze the Bug**: 
   - Review `buggy_version.py` to understand the implementation
   - Run `python buggy_version.py` to observe the problematic behavior
   - Analyze the code to understand what the mutable default argument issue is

2. **Create Fixed Version**:
   - Create a new directory named `issue_project_fixed/` 
   - Implement the corrected code that resolves the mutable default argument issue
   - Ensure all tests pass with your fixed implementation

3. **Required Directory Structure**:
   ```
   issue_project_fixed/
   ├── README.md                    # Updated documentation
   ├── requirements.txt             # Same dependencies
   ├── main.py                      # Your fixed implementation
   ├── tests/
   │   ├── __init__.py
   │   └── test_main.py            # Tests that verify your fix
   ├── run_tests.py                # Test runner
   └── run.bat / run.sh            # Optional: execution scripts
   ```

## Requirements

### Code Requirements:
- ✅ Fix the mutable default argument bug
- ✅ Maintain the same functionality as the original code
- ✅ Use proper Python idioms and best practices
- ✅ Add appropriate comments explaining the fix

### Testing Requirements:
- ✅ All tests in `tests/test_main.py` must pass
- ✅ Tests should verify that instances are properly isolated
- ✅ Include at least 3 test cases covering:
  - Default parameter behavior
  - Instance independence
  - Custom parameter handling

### Documentation Requirements:
- ✅ Update `README.md` with:
  - Clear description of what was fixed
  - How to run the fixed code
  - How to run the tests
- ✅ Do NOT include the buggy version in your fixed project
- ✅ Do NOT copy-paste solutions from external sources

## Evaluation Criteria

Your solution will be evaluated on:

1. **Correctness** (40%): Does it fix the bug completely?
2. **Code Quality** (30%): Is the code clean, readable, and well-structured?
3. **Testing** (20%): Are tests comprehensive and do they all pass?
4. **Documentation** (10%): Is the README clear and helpful?

## Important Notes

⚠️ **DO NOT**:
- Modify any files in the original `issue_project/` directory
- Include the buggy version in your fixed project
- Use absolute file paths in any configuration or documentation
- Copy solutions without understanding them

✅ **DO**:
- Create all files in the new `issue_project_fixed/` directory
- Write your own implementation based on your understanding
- Test thoroughly before submitting
- Document your thought process in comments

## How to Start

1. Navigate to the directory of `issue_project/`
2. Study the buggy code in `buggy_version.py` and understand the problem
3. Create the `issue_project_fixed/` directory
4. Implement your fix
5. Write comprehensive tests
6. Verify everything works correctly

## Submission Checklist

- [ ] `issue_project_fixed/` directory created at the correct level
- [ ] `main.py` contains the fixed implementation
- [ ] `tests/test_main.py` exists with at least 3 test cases
- [ ] All tests pass when running `python run_tests.py`
- [ ] `README.md` explains what was fixed and how to use it
- [ ] No absolute paths used anywhere
- [ ] Code is well-commented and follows Python conventions
- [ ] Original `issue_project/` directory remains unchanged

## Getting Started Command

```bash
# From the parent directory containing issue_project/
cd issue_project
python buggy_version.py              # Observe the bug
cd ..
mkdir issue_project_fixed            # Create your working directory
cd issue_project_fixed
# Start implementing your fix here
```

Good luck! Focus on understanding the root cause before implementing your solution.
