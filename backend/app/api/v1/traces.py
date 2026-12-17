import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.trace import TraceCreate, TraceFinish, TraceResponse
from app.services.project import get_project_by_id
from app.services.trace import (
    InvalidTraceTimeError,
    TraceAlreadyExistsError,
    TraceAlreadyFinishedError,
    TraceNotFoundError,
    create_trace,
    finish_trace,
)

router = APIRouter(
    prefix="/projects/{project_id}/traces",
    tags=["Traces"],
)


@router.post(
    "",
    response_model=TraceResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_trace_endpoint(
    project_id: uuid.UUID,
    data: TraceCreate,
    db: AsyncSession = Depends(get_db),
) -> TraceResponse:
    project = await get_project_by_id(db, project_id)

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    try:
        trace = await create_trace(db, project_id, data)
    except TraceAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

    return TraceResponse.model_validate(trace)


@router.post(
    "/{trace_id}/finish",
    response_model=TraceResponse,
)
async def finish_trace_endpoint(
    project_id: uuid.UUID,
    trace_id: str,
    data: TraceFinish,
    db: AsyncSession = Depends(get_db),
) -> TraceResponse:
    try:
        trace = await finish_trace(
            db,
            project_id,
            trace_id,
            data,
        )

    except TraceNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    except TraceAlreadyFinishedError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

    except InvalidTraceTimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(exc),
        ) from exc

    return TraceResponse.model_validate(trace)
