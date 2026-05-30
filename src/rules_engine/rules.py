def evaluate_run_state(state) -> list[dict]:
    alerts: list[dict] = []

    product_type = state.get("product_type")
    ibp_time_min = state.get("ibp_time_min")

    if product_type == "gasoil" and ibp_time_min is not None and ibp_time_min > 15:
        alerts.append({"event_name": "norm_deviation", "severity": "P2"})

    if state.get("max_temp_reached") and not state.get("last_drop_detected"):
        alerts.append({"event_name": "max_temp_alarm", "severity": "P1"})

    if state.get("door_open") and state.get("run_active"):
        alerts.append({"event_name": "door_open_alarm", "severity": "P1"})

    return alerts
