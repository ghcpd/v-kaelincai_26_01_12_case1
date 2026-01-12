"""
Pytest configuration for the fixed FakeUserAgent tests
"""

import sys
import os

# Add the parent directory to the path so tests can import main
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
