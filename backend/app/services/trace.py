import uuid

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.trace import Trace
from app.schemas.trace import TraceCreate


class TraceAlreadyExistsError(Exception):
    pass


async def create_trace(
    db: AsyncSession,
    project_id: uuid.UUID,
    data: TraceCreate,
) -> Trace:
    statement = (
        insert(Trace)
        .values(
            project_id=project_id,
            trace_id=data.trace_id,
            name=data.name,
            agent_version=data.agent_version,
            status="running",
            started_at=data.started_at,
            input_data=data.input_data,
        )
        .on_conflict_do_nothing(
            index_elements=["project_id", "trace_id"],
        )
        .returning(Trace)
    )

    result = await db.execute(statement)
    trace = result.scalar_one_or_none()

    if trace is None:
        await db.rollback()
        raise TraceAlreadyExistsError("Trace already exists in this project")

    await db.commit()

    return trace
