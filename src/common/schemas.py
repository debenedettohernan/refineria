from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, field_validator


def _validate_timestamp_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("timestamp_utc must be timezone-aware UTC")
    if value.utcoffset() is None or value.utcoffset().total_seconds() != 0:
        raise ValueError("timestamp_utc must be UTC")
    return value


class TelemetryPoint(BaseModel):
    model_config = ConfigDict(extra="forbid")

    timestamp_utc: datetime
    site_id: str
    lab_id: str
    equipment_id: str
    equipment_type: Literal["distiller", "densimeter"]
    run_id: str
    sample_id: str
    product_type: str
    variable: str
    value: float
    unit: str
    quality_flag: str
    source_protocol: str
    ingestion_id: str

    @field_validator("timestamp_utc")
    @classmethod
    def validate_timestamp_utc(cls, value: datetime) -> datetime:
        return _validate_timestamp_utc(value)


class EventRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    timestamp_utc: datetime
    equipment_id: str
    run_id: str
    event_name: str
    severity: Literal["P1", "P2", "P3"]

    @field_validator("timestamp_utc")
    @classmethod
    def validate_timestamp_utc(cls, value: datetime) -> datetime:
        return _validate_timestamp_utc(value)
