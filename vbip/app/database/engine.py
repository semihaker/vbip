"""
SQLAlchemy engine and session factory.

Provides async-compatible engine creation and session management.
"""

from __future__ import annotations

from contextlib import contextmanager
from typing import Generator

from loguru import logger
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.exceptions import DatabaseConnectionError
from app.core.settings import Settings
from app.database.base import Base

# Import all models so metadata is registered
import app.models.db.event  # noqa: F401
import app.models.db.risk_score  # noqa: F401
import app.models.db.session  # noqa: F401


class DatabaseEngine:
    """
    Manages the SQLAlchemy engine and session factory.

    Usage::

        db = DatabaseEngine(settings)
        db.init()
        with db.session() as sess:
            sess.query(...)
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._engine = None
        self._session_factory = None

    def init(self) -> None:
        """Create the engine, session factory, and all tables."""
        try:
            db_cfg = self._settings.database
            connect_args: dict = {}

            # SQLite-specific configuration
            if "sqlite" in db_cfg.url:
                connect_args = {"check_same_thread": False}

            self._engine = create_engine(
                db_cfg.url,
                echo=db_cfg.echo,
                pool_pre_ping=True,
                connect_args=connect_args,
            )
            self._session_factory = sessionmaker(
                bind=self._engine,
                autocommit=False,
                autoflush=False,
                expire_on_commit=False,
            )

            # Create all tables
            Base.metadata.create_all(self._engine)
            logger.info("Database engine initialised: {}", db_cfg.url)

        except Exception as exc:
            logger.error("Failed to initialise database: {}", exc)
            raise DatabaseConnectionError(f"Database init failed: {exc}") from exc

    @contextmanager
    def session(self) -> Generator[Session, None, None]:
        """
        Provide a transactional session scope.

        Commits on success, rolls back on exception.
        """
        if self._session_factory is None:
            raise DatabaseConnectionError("Database engine not initialised. Call init() first.")

        sess = self._session_factory()
        try:
            yield sess
            sess.commit()
        except Exception:
            sess.rollback()
            raise
        finally:
            sess.close()

    def dispose(self) -> None:
        """Dispose of the engine and connection pool."""
        if self._engine is not None:
            self._engine.dispose()
            logger.info("Database engine disposed.")

    @property
    def engine(self):
        """Return the underlying SQLAlchemy engine."""
        return self._engine
