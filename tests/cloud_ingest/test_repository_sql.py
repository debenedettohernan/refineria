from src.cloud_ingest.repository import telemetry_insert_sql


def test_insert_sql_targets_table():
    sql = telemetry_insert_sql()

    assert "INSERT INTO telemetry_points" in sql


def test_insert_sql_includes_full_telemetry_point_contract():
    sql = telemetry_insert_sql()

    for column in [
        "timestamp_utc",
        "site_id",
        "lab_id",
        "equipment_id",
        "equipment_type",
        "run_id",
        "sample_id",
        "product_type",
        "variable",
        "value",
        "unit",
        "quality_flag",
        "source_protocol",
        "ingestion_id",
    ]:
        assert column in sql
        assert f"%({column})s" in sql


def test_insert_sql_is_idempotent_by_ingestion_id():
    sql = telemetry_insert_sql()

    assert "ON CONFLICT (ingestion_id) DO NOTHING" in sql
