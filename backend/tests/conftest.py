from httpx import ASGITransport, AsyncClient
from app.main import app as fastapi_app
import app.models  # noqa: F401
from sqlalchemy import text

from app.db.base import Base
from collections.abc import AsyncGenerator

import pytest_asyncio
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine
from sqlalchemy.pool import NullPool

from app.db.session import database_url, get_db

TEST_DATABASE_URL = database_url.set(database="agentops_test")


@pytest_asyncio.fixture
async def test_engine() -> AsyncGenerator[AsyncEngine, None]:
    engine = create_async_engine(
        TEST_DATABASE_URL,
        poolclass=NullPool,
    )

    try:
        yield engine
    finally:
        await engine.dispose()


@pytest_asyncio.fixture
async def initialized_db(
    test_engine: AsyncEngine,
) -> AsyncEngine:
    async with test_engine.begin() as conn:
        result = await conn.execute(text("SELECT current_database()"))

        if result.scalar_one() != "agentops_test":
            raise RuntimeError("Refusing to modify a non-test database")

        await conn.run_sync(Base.metadata.create_all)

    return test_engine


@pytest_asyncio.fixture
async def db_session(
    initialized_db: AsyncEngine,
) -> AsyncGenerator[AsyncSession, None]:
    async with initialized_db.connect() as connection:
        transaction = await connection.begin()

        try:
            async with AsyncSession(
                bind=connection,
                expire_on_commit=False,
                join_transaction_mode="create_savepoint",
            ) as session:
                yield session
        finally:
            await transaction.rollback()


@pytest_asyncio.fixture
async def client(
    db_session: AsyncSession,
) -> AsyncGenerator[AsyncClient, None]:
    async def override_get_db():
        yield db_session

    fastapi_app.dependency_overrides[get_db] = override_get_db

    try:
        async with AsyncClient(
            transport=ASGITransport(app=fastapi_app),
            base_url="http://test",
        ) as test_client:
            yield test_client
    finally:
        fastapi_app.dependency_overrides.pop(get_db, None)
