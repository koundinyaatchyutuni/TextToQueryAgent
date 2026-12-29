from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All settings the app needs, validated once at startup."""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        hide_input_in_errors=True,
        env_file_encoding="utf-8",
    )

    database_url: SecretStr = Field(min_length=1)
  
    gemini_api_key: SecretStr = Field(min_length=1)

    environment: Literal["dev", "qa", "prod"] = "dev"

    gemini_model: str = "gemini-helium"

    statement_timeout_ms: int = Field(default=5000, gt=0)

    max_attempts: int = 3

    max_rows: int = Field(
        default=1000,
        gt=0,
        le=10000,
        description="Maximum number of rows to fetch from the database",
    )

    max_tool_iterations: int = 10

    redis_url: SecretStr = SecretStr("redis://localhost:6379/0")

    postgres_user: str = "Guest"

    postgres_password: SecretStr = Field(min_length=1)

    postgres_db: str = "pagila"

    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    db_pool_min: int = Field(default=1, ge=0)


@lru_cache
def get_settings() -> Settings:
    """Get the settings, cached for performance."""
    return Settings()
