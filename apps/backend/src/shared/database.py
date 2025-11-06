"""
Database Connection Manager
SQLAlchemy async configuration with proper session management
"""

import contextlib
from typing import Any, AsyncIterator
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncConnection,
    AsyncEngine,
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import text
from src.shared.config import settings


# Base class for all models
class Base(DeclarativeBase):
    pass


class DatabaseSessionManager:
    """
    Modern async database session manager with context managers
    Provides proper resource management and connection pooling
    """

    def __init__(self, host: str, engine_kwargs: dict[str, Any] | None = None):
        if engine_kwargs is None:
            engine_kwargs = {}

        self._engine: AsyncEngine | None = create_async_engine(host, **engine_kwargs)
        self._sessionmaker = async_sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self._engine,
            class_=AsyncSession,
            expire_on_commit=False,
        )

    async def close(self):
        """Close database engine and cleanup resources"""
        if self._engine is None:
            raise Exception("DatabaseSessionManager is not initialized")

        await self._engine.dispose()
        self._engine = None
        self._sessionmaker = None

    @contextlib.asynccontextmanager
    async def connect(self) -> AsyncIterator[AsyncConnection]:
        """
        Context manager for database connections
        Use for raw SQL operations or migrations
        """
        if self._engine is None:
            raise Exception("DatabaseSessionManager is not initialized")

        async with self._engine.begin() as connection:
            try:
                yield connection
            except Exception:
                await connection.rollback()
                raise

    @contextlib.asynccontextmanager
    async def session(self) -> AsyncIterator[AsyncSession]:
        """
        Context manager for database sessions
        Use for ORM operations (recommended for most cases)
        """
        if self._sessionmaker is None:
            raise Exception("DatabaseSessionManager is not initialized")

        session = self._sessionmaker()
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

    async def test_connection(self):
        """Test database connection"""
        try:
            async with self.connect() as conn:
                await conn.execute(text("SELECT 1"))
            print("Database connection established")
        except Exception as e:
            print(f"Database connection failed: {e}")
            raise


# Initialize global session manager
sessionmanager = DatabaseSessionManager(
    settings.database_url.replace("postgresql://", "postgresql+asyncpg://"),
    {
        "echo": False,
        "future": True,
        "pool_size": 20,
        "max_overflow": 30,
        "pool_pre_ping": True,
        "pool_recycle": 3600,
        "connect_args": {
            "server_settings": {"application_name": "fastapi_auth_boilerplate", "jit": "off"},
        },
    },
)


async def get_db() -> AsyncIterator[AsyncSession]:
    """
    Dependency for FastAPI to get database session
    
    Usage:
        async def endpoint(session: AsyncSession = Depends(get_db)):
            # Your code here
    """
    async with sessionmanager.session() as session:
        yield session
