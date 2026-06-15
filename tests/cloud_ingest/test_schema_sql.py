from pathlib import Path


def _schema_sql() -> str:
    return Path("src/cloud_ingest/schema.sql").read_text(encoding="utf-8")


def test_schema_contains_full_telemetry_point_contract():
    sql = _schema_sql()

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


def test_schema_enforces_ingestion_id_uniqueness():
    sql = _schema_sql()

    assert "ingestion_id TEXT NOT NULL UNIQUE" in sql


def test_schema_adds_initial_query_indexes():
    sql = _schema_sql()

    assert "idx_telemetry_points_equipment_time" in sql
    assert "idx_telemetry_points_run_time" in sql
    assert "idx_telemetry_points_variable_time" in sql
