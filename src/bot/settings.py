from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class BaseConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore',
    )


class BotSettings(BaseConfig):
    TOKEN: str


class LoggingSettings(BaseConfig):
    LOG_FILE: str
    LOG_FORMAT: str
