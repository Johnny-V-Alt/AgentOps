from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import Project
from app.schemas.project import ProjectCreate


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
