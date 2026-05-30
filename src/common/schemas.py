from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class TelemetryPoint(BaseModel):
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


class EventRecord(BaseModel):
    timestamp_utc: datetime
    equipment_id: str
    run_id: str
    event_name: str
    severity: Literal["P1", "P2", "P3"]
