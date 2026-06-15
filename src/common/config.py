from typing import Literal

from pydantic import BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class MQTTSettings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    broker_host: str = Field(default="localhost", validation_alias="MQTT_BROKER_HOST")
    broker_port: int = Field(default=1883, validation_alias="MQTT_BROKER_PORT")
    username: str | None = Field(default=None, validation_alias="MQTT_USERNAME")
    password: SecretStr | None = Field(default=None, validation_alias="MQTT_PASSWORD")
    tls_enabled: bool = Field(default=False, validation_alias="MQTT_TLS_ENABLED")
    telemetry_topic_filter: str = Field(
        default="refinery/+/+/+/telemetry",
        validation_alias="MQTT_TELEMETRY_TOPIC_FILTER",
    )


class DatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    host: str = Field(default="localhost", validation_alias="POSTGRES_HOST")
    port: int = Field(default=5432, validation_alias="POSTGRES_PORT")
    user: str = Field(validation_alias="POSTGRES_USER")
    password: SecretStr = Field(validation_alias="POSTGRES_PASSWORD")
    database: str = Field(validation_alias="POSTGRES_DB")


class APISettings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    host: str = Field(default="127.0.0.1", validation_alias="API_HOST")
    port: int = Field(default=8000, validation_alias="API_PORT")


class LIMSSettings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    base_url: str | None = Field(default=None, validation_alias="LIMS_BASE_URL")
    token: SecretStr | None = Field(default=None, validation_alias="LIMS_TOKEN")
    timeout_s: float = Field(default=5.0, validation_alias="LIMS_TIMEOUT_S")


class EdgeEquipmentConfig(BaseModel):
    id: str
    type: Literal["distiller", "densimeter"]
    protocol: Literal["serial", "modbus_rtu", "modbus_tcp", "opc_ua", "ethernet"]
    port: str
    baud_rate: int | None = None
    parser: Literal["optidist", "dma"]
