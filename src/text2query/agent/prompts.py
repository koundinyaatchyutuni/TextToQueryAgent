"""Prompt templates.

TODO(S3-T07): order content stable-first so prompt caching works.
Version your prompts (PROMPT_VERSION = "v1") and log the version with every request.
"""

from pydantic import BaseModel, Field

PROMPT_VERSION = "v1"

SYSTEM_PROMPT = """You are an expert at turning questions into SQL for a PostgreSQL database.

Rules:
- Write exactly one SELECT statement. Never change data or tables.
- Use only the tables and columns listed below. Never invent names.
- Join tables using the FK lines.
- Always end with a LIMIT of at most {max_rows}.

Database schema:
{schema}"""


class SQLAnswer(BaseModel):
    """The reply we want from Gemini."""

    sql: str = Field(description="One PostgreSQL SELECT statement")
    explanation: str = Field(description="What the query does, in one or two simple sentences")


def build_system_prompt(schema_text: str, max_rows: int) -> str:
    """Fill in the prompt with the real schema and row limit."""
    return SYSTEM_PROMPT.format(schema=schema_text, max_rows=max_rows)
