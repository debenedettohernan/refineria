CREATE TABLE IF NOT EXISTS telemetry_points (
  timestamp_utc TIMESTAMPTZ NOT NULL,
  site_id TEXT NOT NULL,
  lab_id TEXT NOT NULL,
  equipment_id TEXT NOT NULL,
  run_id TEXT NOT NULL,
  variable TEXT NOT NULL,
  value DOUBLE PRECISION NOT NULL,
  unit TEXT NOT NULL,
  ingestion_id TEXT NOT NULL UNIQUE
);
