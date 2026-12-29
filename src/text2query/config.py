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

    max_attempts: int = Field(default=3, gt=0)

    max_rows: int = Field(
        default=1000,
        gt=0,
        le=10000,
        description="Maximum number of rows to fetch from the database",
    )

    max_tool_iterations: int = Field(default=10, gt=0)

    redis_url: SecretStr = SecretStr("redis://localhost:6379/0")

    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    db_pool_min: int = Field(default=1, ge=0)

    db_pool_max: int = Field(default=10, gt=0)

    llm_timeout_s: float = Field(default=60, gt=0)

    llm_max_retries: int = Field(default=2, ge=0)


@lru_cache
def get_settings() -> Settings:
    """Get the settings, cached for performance."""
    return Settings()
