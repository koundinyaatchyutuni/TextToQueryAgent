"""Shared pytest fixtures.

TODO(S1-T08): fake LLM client fixture (CI must never call the real API).
"""

from collections.abc import Iterator

import psycopg
import pytest
from pydantic import ValidationError

from text2query.config import get_settings


@pytest.fixture
def db_conn() -> Iterator[psycopg.Connection]:
    """Connect to the sample database, or skip the test when it isn't available (as in CI)."""
    try:
        url = get_settings().database_url.get_secret_value()
        conn = psycopg.connect(url, connect_timeout=5)
    except (ValidationError, psycopg.OperationalError) as error:
        pytest.skip(f"sample database not available: {type(error).__name__}")
    with conn:
        yield conn
        conn.rollback()  # tests must never change the sample data
