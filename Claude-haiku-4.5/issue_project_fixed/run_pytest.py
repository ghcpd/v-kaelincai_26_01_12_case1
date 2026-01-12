#!/usr/bin/env python
"""
Pytest wrapper that handles the type hint compatibility issue
This script runs tests using unittest discovery instead of pytest's AST rewriting
"""

import sys
import subprocess

def run_with_pytest_no_rewrite():
    """Run pytest with assertion rewriting disabled"""
    cmd = [
        sys.executable, 
        "-m", 
        "pytest", 
        "tests/test_main.py",
        "-v",
        "--assert=plain",  # Disable assertion rewriting
        "-p", "no:cacheprovider",  # Disable cache provider
    ]
    return subprocess.run(cmd).returncode

if __name__ == "__main__":
    # Try with assertion rewriting disabled
    exit_code = run_with_pytest_no_rewrite()
    sys.exit(exit_code)
