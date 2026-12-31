"""Ask a question in plain English and print the SQL."""

import argparse
import asyncio
import logging

import psycopg

from text2query.agent.orchestrator import Orchestrator
from text2query.config import get_settings
from text2query.llm.client import LLMClient, build_genai_client
from text2query.schema.introspector import SchemaCache


async def main() -> None:
    parser = argparse.ArgumentParser(description="Turn a question into SQL.")
    parser.add_argument("question")
    question = parser.parse_args().question

    settings = get_settings()
    logging.basicConfig(level=settings.log_level)
    client = build_genai_client(settings)
    llm = LLMClient(client, settings.gemini_model)
    agent = Orchestrator(llm, SchemaCache(), settings.max_rows)

    # autocommit: don't hold a transaction open while waiting for Gemini
    with psycopg.connect(settings.database_url.get_secret_value(), autocommit=True) as conn:
        result = await agent.answer(question, conn)

    print(result.sql)
    print(result.explanation)


if __name__ == "__main__":
    asyncio.run(main())
