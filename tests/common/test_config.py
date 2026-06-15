import pytest
from pydantic import ValidationError

from src.common.config import DatabaseSettings, EdgeEquipmentConfig, MQTTSettings


def test_mqtt_settings_use_safe_local_defaults(monkeypatch):
    monkeypatch.delenv("MQTT_BROKER_HOST", raising=False)
    monkeypatch.delenv("MQTT_BROKER_PORT", raising=False)

    settings = MQTTSettings()

    assert settings.broker_host == "localhost"
    assert settings.broker_port == 1883
    assert settings.telemetry_topic_filter == "refinery/+/+/+/telemetry"


def test_database_settings_require_operational_secrets(monkeypatch):
    for name in ["POSTGRES_USER", "POSTGRES_PASSWORD", "POSTGRES_DB"]:
        monkeypatch.delenv(name, raising=False)

    with pytest.raises(ValidationError) as exc_info:
        DatabaseSettings()

    message = str(exc_info.value)
    assert "POSTGRES_USER" in message
    assert "POSTGRES_PASSWORD" in message
    assert "POSTGRES_DB" in message


def test_database_settings_read_environment(monkeypatch):
    monkeypatch.setenv("POSTGRES_HOST", "db.local")
    monkeypatch.setenv("POSTGRES_PORT", "15432")
    monkeypatch.setenv("POSTGRES_USER", "lab_user")
    monkeypatch.setenv("POSTGRES_PASSWORD", "secret")
    monkeypatch.setenv("POSTGRES_DB", "lab_iot")

    settings = DatabaseSettings()

    assert settings.host == "db.local"
    assert settings.port == 15432
    assert settings.user == "lab_user"
    assert settings.password.get_secret_value() == "secret"
    assert settings.database == "lab_iot"


def test_edge_equipment_config_is_explicit():
    equipment = EdgeEquipmentConfig(
        id="OPTIDIST-01",
        type="distiller",
        protocol="serial",
        port="COM3",
        baud_rate=9600,
        parser="optidist",
    )

    assert equipment.id == "OPTIDIST-01"
    assert equipment.parser == "optidist"
