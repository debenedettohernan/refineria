def telemetry_insert_sql() -> str:
    return """
    INSERT INTO telemetry_points
    (
      timestamp_utc,
      site_id,
      lab_id,
      equipment_id,
      equipment_type,
      run_id,
      sample_id,
      product_type,
      variable,
      value,
      unit,
      quality_flag,
      source_protocol,
      ingestion_id
    )
    VALUES
    (
      %(timestamp_utc)s,
      %(site_id)s,
      %(lab_id)s,
      %(equipment_id)s,
      %(equipment_type)s,
      %(run_id)s,
      %(sample_id)s,
      %(product_type)s,
      %(variable)s,
      %(value)s,
      %(unit)s,
      %(quality_flag)s,
      %(source_protocol)s,
      %(ingestion_id)s
    )
    ON CONFLICT (ingestion_id) DO NOTHING
    """
