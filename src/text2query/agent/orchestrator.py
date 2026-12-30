"""The agent: turns a question into a validated, executed answer.

TODO(S2-T05): v2: validate + execute, feed errors back, max_attempts.
TODO(S3-T04): v3: the manual function-calling loop (handle every way a response can end;
    max iterations; time + token budget).
TODO(S3-T08): conversation history for follow-ups.
TODO(S4-T07): clarifying questions for ambiguous input.
"""

import logging
from dataclasses import dataclass

import psycopg

from text2query.agent.prompts import PROMPT_VERSION, SQLAnswer, build_system_prompt
from text2query.llm.client import LLMClient, LLMUsage
from text2query.schema.introspector import SchemaCache

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class AgentResult:
    """What the agent gives back for one question."""

    sql: str
    explanation: str
    usage: LLMUsage


class Orchestrator:
    """Runs the steps that turn a question into SQL."""

    def __init__(self, llm: LLMClient, schema_cache: SchemaCache, max_rows: int) -> None:
        self.llm = llm
        self.schema_cache = schema_cache
        self.max_rows = max_rows

    async def answer(self, question: str, conn: psycopg.Connection) -> AgentResult:
        """Turn one question into SQL. The SQL is not run yet."""
        schema = self.schema_cache.get(conn)
        system = build_system_prompt(schema.text, self.max_rows)
        logger.info("prompt=%s schema=%s", PROMPT_VERSION, schema.version)
        response = await self.llm.interact(question, system=system, output_model=SQLAnswer)
        answer = SQLAnswer.model_validate_json(response.text)
        return AgentResult(sql=answer.sql, explanation=answer.explanation, usage=response.usage)
