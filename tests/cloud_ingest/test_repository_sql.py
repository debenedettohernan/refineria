from src.cloud_ingest.repository import telemetry_insert_sql


def test_insert_sql_targets_table():
    sql = telemetry_insert_sql()

    assert "INSERT INTO telemetry_points" in sql
