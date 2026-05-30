# LIMS Contract (MVP)

## Outbound Payload: Platform -> LIMS

- `run_id` (string)
- `sample_id` (string)
- `equipment_id` (string)
- `timestamp_utc` (ISO-8601 UTC)

## Inbound Context: LIMS -> Platform

- `run_id` (string)
- `sample_id` (string)
- `product_type` (string)
- `norm_code` (string)

## Notes

- `run_id + sample_id` identify the analysis context.
- `timestamp_utc` must be generated in UTC.
