"""Diagnostic: import pytest plugins and verify AST compilation isn't corrupted."""
import importlib
import ast

plugins = [
    'anyio.pytest_plugin',
    'flaky.flaky_pytest_plugin',
    'pytest_asyncio.plugin',
    'pytest_cov.plugin',
    'pytest_flask.plugin',
    'pytest_mock',
    'pytest_repeat',
    'pytest_timeout',
    'xdist.plugin',
    'respx.plugin',
]

for p in plugins:
    try:
        importlib.import_module(p)
        tree = ast.parse('def test_x():\n    assert True')
        code = ast.fix_missing_locations(tree)
        compile(code, '<test>', 'exec')
        print(f'{p}: import OK, AST compile OK')
    except Exception as exc:
        print(f'{p}: FAILED -> {type(exc).__name__}: {exc}')
        raise
