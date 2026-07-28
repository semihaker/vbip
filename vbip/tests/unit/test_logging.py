"""Unit tests for logging setup."""

import logging as std_logging

from app.utils.logging import InterceptHandler


def test_intercept_handler():
    handler = InterceptHandler()
    record = std_logging.LogRecord(
        name="test",
        level=std_logging.WARNING,
        pathname="test.py",
        lineno=1,
        msg="Test warning",
        args=(),
        exc_info=None,
    )
    # The handler should process the stdlib record without error
    handler.emit(record)
