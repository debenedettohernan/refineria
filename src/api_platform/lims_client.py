from datetime import datetime, timezone


def build_result_payload(run_id: str, sample_id: str, equipment_id: str) -> dict[str, str]:
    return {
        "run_id": run_id,
        "sample_id": sample_id,
        "equipment_id": equipment_id,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
