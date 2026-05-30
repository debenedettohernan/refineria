import pytest
from pydantic import ValidationError

from src.common.schemas import EventRecord, TelemetryPoint


def _valid_telemetry_point_payload():
    return {
        "timestamp_utc": "2026-05-30T12:00:00Z",
        "site_id": "site-1",
        "lab_id": "lab-1",
        "equipment_id": "eq-123",
        "equipment_type": "distiller",
        "run_id": "run-42",
        "sample_id": "sample-7",
        "product_type": "gin",
        "variable": "condenser_temp",
        "value": 78.5,
        "unit": "C",
        "quality_flag": "good",
        "source_protocol": "modbus",
        "ingestion_id": "ing-9",
    }


def _valid_event_record_payload():
    return {
        "timestamp_utc": "2026-05-30T12:00:00Z",
        "equipment_id": "eq-123",
        "run_id": "run-42",
        "event_name": "first_drop_detected",
        "severity": "P2",
    }


def test_telemetry_point_builds_with_condenser_temp_variable():
    point = TelemetryPoint(**_valid_telemetry_point_payload())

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
    EventRecord(**_valid_event_record_payload())

    with pytest.raises(ValidationError):
        EventRecord(
            timestamp_utc="2026-05-30T12:00:00Z",
            equipment_id="eq-123",
            run_id="run-42",
            event_name="first_drop_detected",
            severity="P0",
        )


@pytest.mark.parametrize(
    ("model_cls", "payload_factory"),
    [
        (TelemetryPoint, _valid_telemetry_point_payload),
        (EventRecord, _valid_event_record_payload),
    ],
)
def test_models_reject_extra_unexpected_field(model_cls, payload_factory):
    payload = payload_factory()
    payload["unexpected"] = "not-allowed"

    with pytest.raises(ValidationError):
        model_cls(**payload)


@pytest.mark.parametrize(
    "invalid_timestamp",
    [
        "2026-05-30T12:00:00",
        "2026-05-30T12:00:00-03:00",
    ],
)
@pytest.mark.parametrize(
    ("model_cls", "payload_factory"),
    [
        (TelemetryPoint, _valid_telemetry_point_payload),
        (EventRecord, _valid_event_record_payload),
    ],
)
def test_models_reject_naive_or_non_utc_timestamp(
    model_cls, payload_factory, invalid_timestamp
):
    payload = payload_factory()
    payload["timestamp_utc"] = invalid_timestamp

    with pytest.raises(ValidationError):
        model_cls(**payload)
