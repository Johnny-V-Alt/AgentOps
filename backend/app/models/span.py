import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKeyConstraint,
    Index,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.trace import Trace


class Span(Base):
    __tablename__ = "spans"

    __table_args__ = (
        ForeignKeyConstraint(
            ["project_id", "trace_id"],
            [Trace.project_id, Trace.trace_id],
            name="fk_spans_trace",
        ),
        Index(
            "ix_spans_trace_start",
            "project_id",
            "trace_id",
            "started_at",
        ),
        CheckConstraint(
            "ended_at >= started_at",
            name="ck_spans_time",
        ),
        CheckConstraint(
            "parent_span_id <> span_id",
            name="ck_spans_not_self",
        ),
        CheckConstraint(
            "status IN ('running', 'completed', 'failed', 'cancelled')",
            name="ck_spans_status",
        ),
    )

    project_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
    )

    trace_id: Mapped[str] = mapped_column(
        String(32),
        primary_key=True,
    )

    span_id: Mapped[str] = mapped_column(
        String(16),
        primary_key=True,
    )

    parent_span_id: Mapped[str | None] = mapped_column(String(16))

    name: Mapped[str] = mapped_column(String(128))

    span_type: Mapped[str] = mapped_column(String(32))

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

    attributes: Mapped[dict[str, Any]] = mapped_column(
        JSONB,
        default=dict,
    )

    error_message: Mapped[str | None] = mapped_column(Text)
