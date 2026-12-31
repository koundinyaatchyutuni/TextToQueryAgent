"""Shared pytest fixtures."""

from collections.abc import Iterator

import psycopg
import pytest
from dotenv import dotenv_values
from pydantic import ValidationError

from text2query.config import get_settings


@pytest.fixture
def db_conn() -> Iterator[psycopg.Connection]:
    """Connect as the app does (read-only), or skip if there is no database (as in CI)."""
    try:
        url = get_settings().database_url.get_secret_value()
        conn = psycopg.connect(url, connect_timeout=5)
    except (ValidationError, psycopg.OperationalError) as error:
        pytest.skip(f"sample database not available: {type(error).__name__}")
    with conn:
        yield conn
        conn.rollback()  # tests must never change the sample data


@pytest.fixture
def admin_conn(db_conn: psycopg.Connection) -> Iterator[psycopg.Connection]:
    """Connect to the same database as the admin user, for tests that need to change something."""
    env = dotenv_values(".env")
    with psycopg.connect(
        host=db_conn.info.host,
        port=db_conn.info.port,
        dbname=db_conn.info.dbname,
        user=env["POSTGRES_USER"],
        password=env["POSTGRES_PASSWORD"],
        connect_timeout=5,
    ) as conn:
        yield conn
        conn.rollback()  # tests must never change the sample data
