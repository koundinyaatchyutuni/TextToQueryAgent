"""Tests for the prompt and the shape of Gemini's answer."""

import pytest
from pydantic import ValidationError

from text2query.agent.prompts import SQLAnswer, build_system_prompt


def test_system_prompt_contains_schema_and_row_limit() -> None:
    prompt = build_system_prompt("film(film_id integer)", max_rows=123)

    assert "film(film_id integer)" in prompt
    assert "LIMIT of at most 123" in prompt
    assert "SELECT" in prompt


def test_sql_answer_reads_valid_json() -> None:
    answer = SQLAnswer.model_validate_json('{"sql": "SELECT 1", "explanation": "Returns 1."}')

    assert answer.sql == "SELECT 1"


def test_sql_answer_rejects_missing_sql() -> None:
    with pytest.raises(ValidationError):
        SQLAnswer.model_validate_json('{"explanation": "No SQL here."}')
