from src.api_platform.lims_client import build_result_payload


def test_result_payload_contains_traceability_fields():
    payload = build_result_payload(run_id="RUN-1", sample_id="S-1", equipment_id="OD-01")
    for key in ["run_id", "sample_id", "equipment_id", "timestamp_utc"]:
        assert key in payload
