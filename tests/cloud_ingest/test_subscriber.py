import json

import pytest

from src.cloud_ingest.subscriber import (
    InvalidTelemetryMessage,
    decode_telemetry_payload,
    parse_telemetry_topic,
    process_telemetry_message,
    validate_topic_matches_payload,
)


def _valid_payload() -> dict:
    return {
        "timestamp_utc": "2026-05-30T12:00:00Z",
        "site_id": "RBB",
        "lab_id": "LAB1",
        "equipment_id": "OD-01",
        "equipment_type": "distiller",
        "run_id": "RUN-1",
        "sample_id": "SAMPLE-1",
        "product_type": "gasoil",
        "variable": "condenser_temp",
        "value": 42.8,
        "unit": "C",
        "quality_flag": "good",
        "source_protocol": "serial",
        "ingestion_id": "ING-1",
    }


def test_parse_telemetry_topic_extracts_identity():
    topic = parse_telemetry_topic("refinery/RBB/LAB1/OD-01/telemetry")

    assert topic.site_id == "RBB"
    assert topic.lab_id == "LAB1"
    assert topic.equipment_id == "OD-01"


@pytest.mark.parametrize(
    "topic",
    [
        "",
        "refinery/RBB/LAB1/OD-01",
        "refinery/RBB/LAB1/OD-01/events",
        "other/RBB/LAB1/OD-01/telemetry",
        "refinery/RBB//OD-01/telemetry",
    ],
)
def test_parse_telemetry_topic_rejects_invalid_topics(topic):
    with pytest.raises(InvalidTelemetryMessage):
        parse_telemetry_topic(topic)


def test_decode_telemetry_payload_validates_schema():
    telemetry = decode_telemetry_payload(json.dumps(_valid_payload()).encode("utf-8"))

    assert telemetry.ingestion_id == "ING-1"
    assert telemetry.equipment_type == "distiller"


def test_decode_telemetry_payload_rejects_invalid_json():
    with pytest.raises(InvalidTelemetryMessage):
        decode_telemetry_payload(b"{bad json")


def test_decode_telemetry_payload_rejects_oversized_message():
    with pytest.raises(InvalidTelemetryMessage):
        decode_telemetry_payload(b"{}", max_payload_bytes=1)


def test_validate_topic_matches_payload_rejects_mismatch():
    topic = parse_telemetry_topic("refinery/RBB/LAB1/OD-99/telemetry")
    telemetry = decode_telemetry_payload(json.dumps(_valid_payload()))

    with pytest.raises(InvalidTelemetryMessage):
        validate_topic_matches_payload(topic, telemetry)


def test_process_telemetry_message_returns_validated_message():
    processed = process_telemetry_message(
        topic="refinery/RBB/LAB1/OD-01/telemetry",
        raw_payload=json.dumps(_valid_payload()),
    )

    assert processed.topic.equipment_id == "OD-01"
    assert processed.telemetry.ingestion_id == "ING-1"
