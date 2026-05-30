from src.rules_engine.rules import evaluate_run_state


def test_ibp_over_15_min_for_gasoil_includes_norm_deviation():
    state = {"product_type": "gasoil", "ibp_time_min": 15.1}

    alerts = evaluate_run_state(state)

    assert any(
        alert["event_name"] == "norm_deviation" and alert["severity"] == "P2"
        for alert in alerts
    )


def test_max_temp_reached_without_last_drop_includes_p1_alarm():
    state = {"max_temp_reached": True, "last_drop_detected": False}

    alerts = evaluate_run_state(state)

    assert any(
        alert["event_name"] == "max_temp_alarm" and alert["severity"] == "P1"
        for alert in alerts
    )


def test_door_open_with_active_run_includes_p1_alarm():
    state = {"door_open": True, "run_active": True}

    alerts = evaluate_run_state(state)

    assert any(
        alert["event_name"] == "door_open_alarm" and alert["severity"] == "P1"
        for alert in alerts
    )
