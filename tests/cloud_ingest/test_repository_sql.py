from src.cloud_ingest.repository import telemetry_insert_sql


def test_insert_sql_targets_table():
    sql = telemetry_insert_sql()

    assert "INSERT INTO telemetry_points" in sql
    assert "(timestamp_utc, site_id, lab_id, equipment_id, run_id, variable, value, unit, ingestion_id)" in sql
    assert "VALUES (%(timestamp_utc)s, %(site_id)s, %(lab_id)s, %(equipment_id)s, %(run_id)s, %(variable)s, %(value)s, %(unit)s, %(ingestion_id)s)" in sql
