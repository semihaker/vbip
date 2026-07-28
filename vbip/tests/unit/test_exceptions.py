"""Unit tests for exception hierarchy."""

import pytest

from app.core.exceptions import DatabaseError, RetailAIError, VideoError


def test_exception_inheritance():
    assert issubclass(VideoError, RetailAIError)
    assert issubclass(DatabaseError, RetailAIError)


def test_exception_message():
    with pytest.raises(VideoError, match="Stream down"):
        raise VideoError("Stream down")
