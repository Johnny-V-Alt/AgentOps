from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine


async def test_database_connection(test_engine: AsyncEngine):
    async with test_engine.connect() as conn:
        result = await conn.execute(text("SELECT current_database()"))

        assert result.scalar_one() == "agentops_test"
