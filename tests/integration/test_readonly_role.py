"""The app's database user must be unable to change anything, whatever SQL it is given."""

import psycopg
import pytest
from psycopg import errors


def test_app_connects_as_the_read_only_user(db_conn: psycopg.Connection) -> None:
    assert db_conn.info.user == "t2q_reader"


def test_can_read(db_conn: psycopg.Connection) -> None:
    assert db_conn.execute("SELECT count(*) FROM film").fetchone() == (1000,)


@pytest.mark.parametrize(
    "sql",
    [
        "DELETE FROM rental",
        "UPDATE film SET title = 'x'",
        "INSERT INTO category (name) VALUES ('x')",
        "TRUNCATE rental",
        "DROP TABLE film",
        "ALTER TABLE film ADD COLUMN x integer",
        "CREATE TABLE x (id integer)",
        "CREATE TEMPORARY TABLE x (id integer)",
        "CREATE ROLE x",
        "SELECT pg_read_file('/etc/passwd')",
        "SELECT * FROM rewards_report(1, 1.0)",  # runs with its owner's rights
    ],
)
def test_forbidden_even_if_read_only_mode_is_turned_off(
    db_conn: psycopg.Connection, sql: str
) -> None:
    """A session can switch read-only mode off, so the missing permissions must stop it."""
    db_conn.execute("SET TRANSACTION READ WRITE")

    with pytest.raises(errors.InsufficientPrivilege):
        db_conn.execute(sql)


def test_writes_are_also_blocked_by_read_only_mode(db_conn: psycopg.Connection) -> None:
    assert db_conn.execute("SHOW transaction_read_only").fetchone() == ("on",)


def test_time_limits_are_set(db_conn: psycopg.Connection) -> None:
    assert db_conn.execute("SHOW statement_timeout").fetchone() == ("5s",)
    assert db_conn.execute("SHOW lock_timeout").fetchone() == ("2s",)
    assert db_conn.execute("SHOW idle_in_transaction_session_timeout").fetchone() == ("30s",)


def test_slow_query_is_cancelled(db_conn: psycopg.Connection) -> None:
    db_conn.execute("SET LOCAL statement_timeout = '200ms'")  # don't wait the full 5 seconds

    with pytest.raises(errors.QueryCanceled):
        db_conn.execute("SELECT pg_sleep(3)")
