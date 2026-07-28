"""Integration tests for database repositories."""

import pytest

from app.database.engine import DatabaseEngine
from app.models.db.session import SessionRecord
from app.repositories.session_repository import SessionRepository


@pytest.fixture
def db_engine(mock_settings):
    """Provide a configured in-memory database engine."""
    engine = DatabaseEngine(mock_settings)
    engine.init()
    yield engine
    engine.dispose()


def test_session_repository_crud(db_engine):
    with db_engine.session() as session:
        repo = SessionRepository(session)

        # Create
        record = SessionRecord(
            session_id="test_session_1",
            video_source="webcam",
            status="running",
        )
        repo.add(record)

        # Read
        fetched = repo.get_by_session_id("test_session_1")
        assert fetched is not None
        assert fetched.video_source == "webcam"
        assert fetched.id is not None

        # Update
        fetched.status = "completed"
        repo.update(fetched)

        # Verify Update
        updated = repo.get_by_id(fetched.id)
        assert updated.status == "completed"

        # Count
        assert repo.count() == 1

        # Delete
        assert repo.delete(updated.id) is True
        assert repo.count() == 0
