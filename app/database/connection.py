from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker

from config.settings import settings

if not settings.database_url:
    raise RuntimeError(
        "DATABASE_URL is not configured."
    )
# The engine is responsible for managing database connections.

engine: Engine = create_engine(
    settings.database_url,
    # It tells to SQLAlchemy to check whether a pooled connection is still alive before using it.
    pool_pre_ping=True,
)

# Session maker is a session factory that creates session objects.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=True,
    expire_on_commit=True,
)