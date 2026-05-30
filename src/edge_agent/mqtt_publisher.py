def build_topic(site_id: str, lab_id: str, equipment_id: str) -> str:
    return f"refinery/{site_id}/{lab_id}/{equipment_id}/telemetry"
