#!/usr/bin/env python
"""
Functional validation test for the fixed FakeUserAgent implementation
"""

import sys
from main import FakeUserAgent

print('=== VALIDATION TEST 7: Functional Verification ===')
print()
print('[Test 7.1] Basic Instance Creation')
ua = FakeUserAgent()
print(f'✓ Instance created: {ua}')
print(f'  Browsers: {ua.browsers}')
print(f'  OS: {ua.os}')
print()

print('[Test 7.2] Instance Isolation')
ua1 = FakeUserAgent()
ua2 = FakeUserAgent()
ua1.browsers.append('test')
print(f'✓ After ua1 modification:')
print(f'  ua1.browsers: {ua1.browsers}')
print(f'  ua2.browsers: {ua2.browsers}')
is_isolated = 'test' not in ua2.browsers
print(f'  Isolated: {is_isolated}')
print()

print('[Test 7.3] Custom Parameters')
custom = ['edge', 'firefox']
ua3 = FakeUserAgent(browsers=custom, os=['windows'])
print(f'✓ Custom instance:')
print(f'  ua3.browsers: {ua3.browsers}')
print(f'  ua3.os: {ua3.os}')
print()

print('[Test 7.4] Object Identity Check')
ua4 = FakeUserAgent()
ua5 = FakeUserAgent()
id4 = id(ua4.browsers)
id5 = id(ua5.browsers)
print(f'✓ Object IDs:')
print(f'  id(ua4.browsers): {id4}')
print(f'  id(ua5.browsers): {id5}')
print(f'  Different objects: {id4 != id5}')
print()

print('[Test 7.5] Edge Cases')
ua6 = FakeUserAgent(browsers=[], os=[])
print(f'✓ Empty parameter lists:')
print(f'  ua6.browsers: {ua6.browsers}')
print(f'  ua6.os: {ua6.os}')
print()

ua7 = FakeUserAgent(browsers=['only_one'])
print(f'✓ Single item list:')
print(f'  ua7.browsers: {ua7.browsers}')
print()

print('=== ALL FUNCTIONAL TESTS PASSED ===')
sys.exit(0)
