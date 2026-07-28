"""Unit tests for utility decorators."""

import pytest

from app.utils.decorators import handle_errors, retry


def test_retry_success():
    attempts = 0

    @retry(max_attempts=3, delay=0.01)
    def flaky_func():
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ValueError("Fail")
        return "Success"

    assert flaky_func() == "Success"
    assert attempts == 3


def test_retry_failure():
    @retry(max_attempts=2, delay=0.01)
    def failing_func():
        raise ValueError("Always fails")

    with pytest.raises(ValueError, match="Always fails"):
        failing_func()


def test_handle_errors():
    @handle_errors(default="fallback", exceptions=(ValueError,))
    def func_that_fails():
        raise ValueError("Oops")

    assert func_that_fails() == "fallback"
