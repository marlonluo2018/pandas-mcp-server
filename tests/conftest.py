"""Shared pytest fixtures.

`run_pandas_code` now ships disabled by default (PANDAS_MCP_ENABLE_CODE_EXECUTION
defaults to False) because its blocklist is bypassable. The suites that exercise
the execution path — and the blocklist itself — must therefore opt in explicitly,
exactly as a real deployment would. This fixture enables it only for those
modules, leaving the secure default in force everywhere else.
"""
import pytest

import core.execution as _execution

_EXECUTION_MODULES = {"test_execution", "test_integration"}


@pytest.fixture(autouse=True)
def _enable_code_execution_when_needed(request):
    module = request.module.__name__.rsplit(".", 1)[-1]
    if module in _EXECUTION_MODULES:
        previous = _execution.ENABLE_CODE_EXECUTION
        _execution.ENABLE_CODE_EXECUTION = True
        try:
            yield
        finally:
            _execution.ENABLE_CODE_EXECUTION = previous
    else:
        yield
