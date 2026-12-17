import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.project import Project


class Trace(Base):
    __tablename__ = "traces"

    __table_args__ = (
        Index("ix_traces_project_started", "project_id", "started_at"),
        CheckConstraint(
            "status IN ('running', 'completed', 'failed', 'cancelled')",
            name="ck_traces_status",
        ),
        CheckConstraint(
            "ended_at >= started_at",
            name="ck_traces_time",
        ),
    )

    project_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(Project.id),
        primary_key=True,
    )

    trace_id: Mapped[str] = mapped_column(
        String(32),
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(String(128))

    agent_version: Mapped[str | None] = mapped_column(String(64))

    status: Mapped[str] = mapped_column(
        String(16),
        default="running",
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
    )

    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    input_data: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB(none_as_null=True),
    )

    output_data: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB(none_as_null=True),
    )

    error_message: Mapped[str | None] = mapped_column(Text)
