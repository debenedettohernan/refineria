def telemetry_insert_sql() -> str:
    return """
    INSERT INTO telemetry_points
    (timestamp_utc, site_id, lab_id, equipment_id, run_id, variable, value, unit, ingestion_id)
    VALUES (%(timestamp_utc)s, %(site_id)s, %(lab_id)s, %(equipment_id)s, %(run_id)s, %(variable)s, %(value)s, %(unit)s, %(ingestion_id)s)
    """
