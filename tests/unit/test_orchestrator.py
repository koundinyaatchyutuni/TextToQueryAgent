"""Tests for the orchestrator. Gemini and the database are both faked."""

from typing import Any
from unittest.mock import AsyncMock, Mock

import pytest
from pydantic import ValidationError

from text2query.agent.orchestrator import AgentResult, Orchestrator
from text2query.agent.prompts import SQLAnswer
from text2query.llm.client import LLMClient, LLMResponse, LLMUsage
from text2query.schema.introspector import Schema, SchemaCache

USAGE = LLMUsage(input_tokens=36, output_tokens=10, thought_tokens=12, cached_tokens=4)


def make_agent(reply: str) -> tuple[Orchestrator, Mock, Mock]:
    """Return an agent whose Gemini always answers `reply`, plus the fake LLM and cache."""
    llm = Mock(spec=LLMClient)
    llm.interact = AsyncMock(return_value=LLMResponse(text=reply, usage=USAGE))
    cache = Mock(spec=SchemaCache)
    cache.get.return_value = Schema(tables=(), text="film(film_id integer)", version="abc123")
    return Orchestrator(llm, cache, max_rows=77), llm, cache


async def test_answer_returns_sql_explanation_and_usage() -> None:
    agent, llm, cache = make_agent('{"sql": "SELECT 1", "explanation": "Returns 1."}')
    conn: Any = object()

    result = await agent.answer("How many films?", conn)

    assert result == AgentResult(sql="SELECT 1", explanation="Returns 1.", usage=USAGE)
    cache.get.assert_called_once_with(conn)
    llm.interact.assert_awaited_once()
    call = llm.interact.await_args
    assert call.args == ("How many films?",)
    assert call.kwargs["output_model"] is SQLAnswer
    assert "film(film_id integer)" in call.kwargs["system"]
    assert "77" in call.kwargs["system"]


async def test_answer_rejects_a_reply_that_is_not_the_expected_json() -> None:
    agent, _, _ = make_agent("Sure! Here is your query: SELECT 1")
    conn: Any = object()

    with pytest.raises(ValidationError):
        await agent.answer("How many films?", conn)
