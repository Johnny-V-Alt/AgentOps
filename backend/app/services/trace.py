import uuid

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.trace import Trace
from app.schemas.trace import TraceCreate, TraceFinish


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


class TraceNotFoundError(Exception):
    pass


class TraceAlreadyFinishedError(Exception):
    pass


class InvalidTraceTimeError(Exception):
    pass


async def finish_trace(
    db: AsyncSession,
    project_id: uuid.UUID,
    trace_id: str,
    data: TraceFinish,
) -> Trace:
    statement = (
        select(Trace)
        .where(
            Trace.project_id == project_id,
            Trace.trace_id == trace_id,
        )
        .with_for_update()
        .execution_options(populate_existing=True)
    )

    try:
        result = await db.execute(statement)
        trace = result.scalar_one_or_none()

        if trace is None:
            raise TraceNotFoundError("Trace not found")

        if trace.status != "running":
            raise TraceAlreadyFinishedError("Trace has already finished")

        if data.ended_at < trace.started_at:
            raise InvalidTraceTimeError("End time cannot be earlier than start time")

        trace.status = data.status
        trace.ended_at = data.ended_at
        trace.output_data = data.output_data
        trace.error_message = data.error_message

        await db.commit()

        return trace

    except Exception:
        await db.rollback()
        raise
