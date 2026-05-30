from src.api_platform.alerts import route_channels


def test_route_channels_p1_uses_all_critical_channels():
    assert route_channels("P1") == ["dashboard", "teams", "sms", "email"]


def test_route_channels_p2_uses_dashboard_and_email():
    assert route_channels("P2") == ["dashboard", "email"]


def test_route_channels_p3_uses_dashboard_only():
    assert route_channels("P3") == ["dashboard"]


def test_route_channels_normalizes_case_and_whitespace():
    assert route_channels(" p1 ") == ["dashboard", "teams", "sms", "email"]
