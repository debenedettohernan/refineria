"""Parsers for raw serial lines from edge instruments."""


def _kv_fields(parts: list[str]) -> dict[str, str]:
    data: dict[str, str] = {}
    for part in parts:
        if "=" not in part:
            continue
        key, value = part.split("=", 1)
        data[key] = value
    return data


def parse_optidist_line(line: str) -> dict[str, str]:
    parts = [p.strip() for p in line.split(",")]
    if len(parts) < 2 or parts[0].upper() != "EVENT":
        return {}

    payload = _kv_fields(parts[2:])

    event_name = parts[1].lower()
    if event_name == "first_drop":
        return {
            "event_name": "first_drop_detected",
            "run_id": payload.get("run", ""),
            "time_s": payload.get("time_s", ""),
        }

    return {
        "event_name": event_name,
        "run_id": payload.get("run", ""),
    }


def parse_dma_line(line: str) -> dict[str, str | float]:
    parts = [p.strip() for p in line.split(",")]
    if len(parts) < 2 or parts[0].upper() != "DMA":
        return {}

    payload = _kv_fields(parts[1:])
    variable = "density"
    raw_value = payload.get(variable)
    if raw_value is None:
        return {}

    try:
        value = float(raw_value)
    except ValueError:
        return {}

    return {
        "variable": variable,
        "value": value,
        "unit": "g/cm3",
        "run_id": payload.get("run", ""),
    }
