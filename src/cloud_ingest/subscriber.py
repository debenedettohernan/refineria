"""Validation helpers for cloud telemetry ingestion."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from pydantic import ValidationError

from src.common.schemas import TelemetryPoint

MAX_PAYLOAD_BYTES = 64 * 1024


class InvalidTelemetryMessage(ValueError):
    """Raised when an MQTT telemetry message cannot be safely ingested."""


@dataclass(frozen=True)
class TelemetryTopic:
    site_id: str
    lab_id: str
    equipment_id: str


@dataclass(frozen=True)
class ProcessedTelemetryMessage:
    topic: TelemetryTopic
    telemetry: TelemetryPoint


def parse_telemetry_topic(topic: str) -> TelemetryTopic:
    parts = topic.split("/")
    if (
        len(parts) != 5
        or parts[0] != "refinery"
        or parts[4] != "telemetry"
        or any(part == "" for part in parts)
    ):
        raise InvalidTelemetryMessage(
            "topic must match refinery/{site_id}/{lab_id}/{equipment_id}/telemetry"
        )

    return TelemetryTopic(site_id=parts[1], lab_id=parts[2], equipment_id=parts[3])


def decode_telemetry_payload(
    raw_payload: bytes | str,
    *,
    max_payload_bytes: int = MAX_PAYLOAD_BYTES,
) -> TelemetryPoint:
    payload_size = _payload_size(raw_payload)
    if payload_size > max_payload_bytes:
        raise InvalidTelemetryMessage("payload exceeds maximum allowed size")

    try:
        data = json.loads(raw_payload)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise InvalidTelemetryMessage("payload must be valid JSON") from exc

    if not isinstance(data, dict):
        raise InvalidTelemetryMessage("payload JSON must be an object")

    try:
        return TelemetryPoint.model_validate(data)
    except ValidationError as exc:
        raise InvalidTelemetryMessage("payload does not match TelemetryPoint") from exc


def validate_topic_matches_payload(
    topic: TelemetryTopic, telemetry: TelemetryPoint
) -> None:
    mismatches = []
    if topic.site_id != telemetry.site_id:
        mismatches.append("site_id")
    if topic.lab_id != telemetry.lab_id:
        mismatches.append("lab_id")
    if topic.equipment_id != telemetry.equipment_id:
        mismatches.append("equipment_id")

    if mismatches:
        fields = ", ".join(mismatches)
        raise InvalidTelemetryMessage(f"topic and payload mismatch: {fields}")


def process_telemetry_message(
    topic: str,
    raw_payload: bytes | str,
    *,
    max_payload_bytes: int = MAX_PAYLOAD_BYTES,
) -> ProcessedTelemetryMessage:
    parsed_topic = parse_telemetry_topic(topic)
    telemetry = decode_telemetry_payload(
        raw_payload,
        max_payload_bytes=max_payload_bytes,
    )
    validate_topic_matches_payload(parsed_topic, telemetry)
    return ProcessedTelemetryMessage(topic=parsed_topic, telemetry=telemetry)


def _payload_size(raw_payload: bytes | str) -> int:
    if isinstance(raw_payload, bytes):
        return len(raw_payload)
    return len(raw_payload.encode("utf-8"))
