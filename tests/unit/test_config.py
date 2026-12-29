"""Tests for the application settings."""

import pytest
from pydantic import ValidationError

from text2query.config import Settings


def test_missing_database_url_raises_clear_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "dummy_key")

    with pytest.raises(ValidationError) as error:
        Settings(_env_file=None)  # ignore the real .env

    assert "database_url" in str(error.value)
