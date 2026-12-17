import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.trace import TraceCreate, TraceResponse
from app.services.project import get_project_by_id
from app.services.trace import TraceAlreadyExistsError, create_trace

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
