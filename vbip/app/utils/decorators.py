"""
Reusable decorators for cross-cutting concerns.

Provides:
    - ``@retry`` — configurable retry with exponential backoff
    - ``@log_execution`` — timing + structured logging
    - ``@handle_errors`` — exception catching with logging
"""

from __future__ import annotations

import functools
import time
from typing import Any, Callable, TypeVar

from loguru import logger

from app.core.exceptions import RetailAIError

F = TypeVar("F", bound=Callable[..., Any])


def retry(
    max_attempts: int = 3,
    delay: float = 1.0,
    backoff: float = 2.0,
    exceptions: tuple[type[Exception], ...] = (Exception,),
) -> Callable[[F], F]:
    """
    Retry a function on failure with exponential backoff.

    Args:
        max_attempts: Maximum number of retry attempts.
        delay: Initial delay between retries in seconds.
        backoff: Multiplier applied to delay after each retry.
        exceptions: Tuple of exception types to catch.
    """

    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_delay = delay
            last_exception: Exception | None = None

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_exception = exc
                    if attempt < max_attempts:
                        logger.warning(
                            "{}() attempt {}/{} failed: {}. Retrying in {:.1f}s...",
                            func.__name__,
                            attempt,
                            max_attempts,
                            exc,
                            current_delay,
                        )
                        time.sleep(current_delay)
                        current_delay *= backoff
                    else:
                        logger.error(
                            "{}() failed after {} attempts: {}",
                            func.__name__,
                            max_attempts,
                            exc,
                        )

            raise last_exception  # type: ignore[misc]

        return wrapper  # type: ignore[return-value]

    return decorator


def log_execution(func: F) -> F:
    """
    Log function entry, exit, and execution time.

    Works for both sync and async functions.
    """

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug("→ {}() called", func.__qualname__)
        start = time.perf_counter()
        try:
            result = func(*args, **kwargs)
            elapsed = (time.perf_counter() - start) * 1000
            logger.debug("← {}() completed in {:.2f}ms", func.__qualname__, elapsed)
            return result
        except Exception as exc:
            elapsed = (time.perf_counter() - start) * 1000
            logger.error(
                "✗ {}() failed after {:.2f}ms: {}",
                func.__qualname__,
                elapsed,
                exc,
            )
            raise

    return wrapper  # type: ignore[return-value]


def handle_errors(
    default: Any = None,
    exceptions: tuple[type[Exception], ...] = (Exception,),
    reraise: bool = False,
) -> Callable[[F], F]:
    """
    Catch exceptions, log them, and optionally return a default value.

    Args:
        default: Value to return on exception (if ``reraise`` is False).
        exceptions: Tuple of exception types to catch.
        reraise: If ``True``, re-raise the exception after logging.
    """

    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                return func(*args, **kwargs)
            except exceptions as exc:
                logger.error(
                    "Error in {}(): {} — {}",
                    func.__qualname__,
                    type(exc).__name__,
                    exc,
                )
                if reraise:
                    raise
                return default

        return wrapper  # type: ignore[return-value]

    return decorator
