from src.edge_agent.mqtt_publisher import build_topic


def test_build_topic_contract():
    assert build_topic(site_id="RBB", lab_id="LAB1", equipment_id="OD-01") == "refinery/RBB/LAB1/OD-01/telemetry"
