CREATE TABLE IF NOT EXISTS telemetry_points (
  timestamp_utc TIMESTAMPTZ NOT NULL,
  site_id TEXT NOT NULL,
  lab_id TEXT NOT NULL,
  equipment_id TEXT NOT NULL,
  equipment_type TEXT NOT NULL,
  run_id TEXT NOT NULL,
  sample_id TEXT NOT NULL,
  product_type TEXT NOT NULL,
  variable TEXT NOT NULL,
  value DOUBLE PRECISION NOT NULL,
  unit TEXT NOT NULL,
  quality_flag TEXT NOT NULL,
  source_protocol TEXT NOT NULL,
  ingestion_id TEXT NOT NULL UNIQUE
);

CREATE INDEX IF NOT EXISTS idx_telemetry_points_equipment_time
  ON telemetry_points (equipment_id, timestamp_utc DESC);

CREATE INDEX IF NOT EXISTS idx_telemetry_points_run_time
  ON telemetry_points (run_id, timestamp_utc DESC);

CREATE INDEX IF NOT EXISTS idx_telemetry_points_variable_time
  ON telemetry_points (variable, timestamp_utc DESC);
