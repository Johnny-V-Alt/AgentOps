from sqlalchemy.exc import IntegrityError
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


async def create_project(
    db: AsyncSession,
    data: ProjectCreate,
) -> Project:
    project = Project(
        name=data.name,
        description=data.description,
    )

    db.add(project)
    await db.commit()
    await db.refresh(project)

    return project


async def list_projects(
    db: AsyncSession,
    offset: int = 0,
    limit: int = 20,
) -> list[Project]:
    statement = (
        select(Project)
        .order_by(Project.created_at.desc(), Project.id.desc())
        .offset(offset)
        .limit(limit)
    )

    result = await db.execute(statement)

    return list(result.scalars().all())


async def get_project_by_id(
    db: AsyncSession,
    project_id: uuid.UUID,
) -> Project | None:
    return await db.get(Project, project_id)


async def update_project(
    db: AsyncSession,
    project: Project,
    data: ProjectUpdate,
) -> Project:
    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(project, field, value)

    await db.commit()
    await db.refresh(project)

    return project


class ProjectInUseError(Exception):
    pass


async def delete_project(
    db: AsyncSession,
    project: Project,
) -> None:
    try:
        await db.delete(project)
        await db.commit()

    except IntegrityError as exc:
        await db.rollback()

        if getattr(exc.orig, "sqlstate", None) == "23503":
            raise ProjectInUseError(
                "Cannot delete a project with existing records"
            ) from exc

        raise
