from contextlib import contextmanager
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import config

# `check_same_thread=False` is needed for SQLite when used across threads (e.g., FastAPI)
engine = create_engine(
    config.db_url,
    connect_args={"check_same_thread": False},
    echo=config.debug,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Dependency-style generator for frameworks like FastAPI."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def session_scope() -> Generator[Session, None, None]:
    """Context manager for services: commits on success, rolls back on error."""
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def init_db() -> None:
    """Create all tables. Importing app.schemas registers every model on Base.metadata."""
    from app import schemas  # noqa: F401  # ensure all models are registered

    schemas.Base.metadata.create_all(bind=engine)
