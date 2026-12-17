import uuid
from datetime import datetime, timezone
from typing import Any, Literal

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator,
    model_validator,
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

    @computed_field
    @property
    def duration_ms(self) -> float | None:
        if self.ended_at is None:
            return None

        duration = self.ended_at - self.started_at

        return round(duration.total_seconds() * 1000, 3)


class TraceFinish(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    status: Literal["completed", "failed", "cancelled"]

    ended_at: AwareDatetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )

    output_data: dict[str, Any] | None = None

    error_message: str | None = Field(
        default=None,
        min_length=1,
    )

    @model_validator(mode="after")
    def validate_result(self) -> "TraceFinish":
        if self.status == "failed" and not self.error_message:
            raise ValueError("Error message is required for failed traces")

        if self.status == "completed" and self.error_message:
            raise ValueError("Completed traces cannot have an error message")

        return self
