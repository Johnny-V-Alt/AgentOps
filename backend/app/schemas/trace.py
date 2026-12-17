import uuid
from datetime import datetime, timezone
from typing import Any, Literal

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


class TraceCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    trace_id: str = Field(
        default_factory=lambda: uuid.uuid4().hex,
        pattern=r"^[0-9a-f]{32}$",
    )

    name: str = Field(min_length=1, max_length=128)

    agent_version: str | None = Field(
        default=None,
        max_length=64,
    )

    started_at: AwareDatetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )

    input_data: dict[str, Any] | None = None

    @field_validator("trace_id")
    @classmethod
    def validate_trace_id(cls, value: str) -> str:
        if value == "0" * 32:
            raise ValueError("Trace ID cannot be all zeros")
        return value


class TraceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    project_id: uuid.UUID
    trace_id: str
    name: str
    agent_version: str | None
    status: Literal["running", "completed", "failed", "cancelled"]
    started_at: datetime
    ended_at: datetime | None
    input_data: dict[str, Any] | None
    output_data: dict[str, Any] | None
    error_message: str | None
