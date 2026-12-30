"""Tests for the Gemini client wrapper. They use a fake client, never the real API."""

import logging
from types import SimpleNamespace
from typing import Any
from unittest.mock import AsyncMock

import pytest
from google.genai.interactions import Interaction
from pydantic import BaseModel

from text2query.config import Settings
from text2query.llm.client import LLMClient, LLMUsage, build_genai_client


def make_interaction(usage: dict[str, int] | None) -> Interaction:
    """Build a Gemini response that answers "Paris" with the given token counts."""
    return Interaction.model_validate(
        {
            "id": "test-id",
            "status": "completed",
            "created": "2026-01-01T00:00:00Z",
            "updated": "2026-01-01T00:00:00Z",
            "steps": [{"type": "model_output", "content": [{"type": "text", "text": "Paris"}]}],
            "usage": usage,
        }
    )


def make_client(result: object) -> tuple[LLMClient, AsyncMock]:
    """Return an LLMClient whose Gemini call gives back `result`, plus the fake call itself."""
    create = AsyncMock(return_value=result)
    fake: Any = SimpleNamespace(aio=SimpleNamespace(interactions=SimpleNamespace(create=create)))
    return LLMClient(fake, "test-model"), create


async def test_interact_returns_text_and_records_usage(caplog: pytest.LogCaptureFixture) -> None:
    client, create = make_client(
        make_interaction(
            {
                "total_input_tokens": 36,
                "total_output_tokens": 10,
                "total_thought_tokens": 12,
                "total_cached_tokens": 4,
            }
        )
    )

    with caplog.at_level(logging.INFO, logger="text2query.llm.client"):
        response = await client.interact("a private question")

    create.assert_awaited_once_with(model="test-model", input="a private question")
    assert response.text == "Paris"
    assert response.usage == LLMUsage(
        input_tokens=36, output_tokens=10, thought_tokens=12, cached_tokens=4
    )
    assert "test-model" in caplog.text
    assert "input_tokens=36" in caplog.text
    assert "a private question" not in caplog.text  # questions can hold private data


@pytest.mark.parametrize(
    ("usage", "expected"),
    [
        (None, LLMUsage(0, 0, 0, 0)),
        ({"total_input_tokens": 36}, LLMUsage(36, 0, 0, 0)),
    ],
)
async def test_missing_token_counts_become_zero(
    usage: dict[str, int] | None, expected: LLMUsage
) -> None:
    client, _ = make_client(make_interaction(usage))

    response = await client.interact("hi")

    assert response.usage == expected


async def test_interact_rejects_a_stream() -> None:
    client, _ = make_client(object())  # anything that is not a full Interaction

    with pytest.raises(TypeError, match="not a stream"):
        await client.interact("hi")


def test_build_genai_client_converts_timeout_and_retries(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql://user:password@localhost/test")
    monkeypatch.setenv("GEMINI_API_KEY", "dummy_key")
    monkeypatch.setenv("LLM_TIMEOUT_S", "1.5")
    monkeypatch.setenv("LLM_MAX_RETRIES", "2")
    settings = Settings(_env_file=None)  # ignore the real .env

    options = build_genai_client(settings)._api_client._http_options

    assert options.timeout == 1500  # seconds -> milliseconds
    assert options.retry_options is not None
    assert options.retry_options.attempts == 3  # first try + 2 retries


async def test_interact_sends_system_prompt_and_output_format() -> None:
    class Answer(BaseModel):
        sql: str

    client, create = make_client(make_interaction(None))

    await client.interact("hi", system="the rules", output_model=Answer)

    create.assert_awaited_once_with(
        model="test-model",
        input="hi",
        system_instruction="the rules",
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Answer.model_json_schema(),
        },
    )
