import pytest
from pydantic import ValidationError

from src.common.schemas import EventRecord, TelemetryPoint


def test_telemetry_point_builds_with_condenser_temp_variable():
    point = TelemetryPoint(
        timestamp_utc="2026-05-30T12:00:00Z",
        site_id="site-1",
        lab_id="lab-1",
        equipment_id="eq-123",
        equipment_type="distiller",
        run_id="run-42",
        sample_id="sample-7",
        product_type="gin",
        variable="condenser_temp",
        value=78.5,
        unit="C",
        quality_flag="good",
        source_protocol="modbus",
        ingestion_id="ing-9",
    )

    assert point.variable == "condenser_temp"


def test_event_record_requires_event_name():
    with pytest.raises(ValidationError):
        EventRecord(
            timestamp_utc="2026-05-30T12:00:00Z",
            equipment_id="eq-123",
            run_id="run-42",
            severity="P1",
        )


def test_event_record_severity_allows_only_p1_p2_p3():
    EventRecord(
        timestamp_utc="2026-05-30T12:00:00Z",
        equipment_id="eq-123",
        run_id="run-42",
        event_name="first_drop_detected",
        severity="P2",
    )

    with pytest.raises(ValidationError):
        EventRecord(
            timestamp_utc="2026-05-30T12:00:00Z",
            equipment_id="eq-123",
            run_id="run-42",
            event_name="first_drop_detected",
            severity="P0",
        )
