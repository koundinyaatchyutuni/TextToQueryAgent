"""Integration tests for the introspector. They need the docker compose database."""

import psycopg
import pytest

from text2query.schema.introspector import Column, ForeignKey, Table, introspect


@pytest.fixture
def tables(db_conn: psycopg.Connection) -> dict[str, Table]:
    return {table.name: table for table in introspect(db_conn)}


def test_film_actor_links_film_and_actor(tables: dict[str, Table]) -> None:
    film_actor = tables["film_actor"]

    assert film_actor.primary_key == ("actor_id", "film_id")
    assert set(film_actor.foreign_keys) == {
        ForeignKey(("actor_id",), "actor", ("actor_id",)),
        ForeignKey(("film_id",), "film", ("film_id",)),
    }


def test_columns_have_types_and_nullability(tables: dict[str, Table]) -> None:
    columns = {column.name: column for column in tables["film"].columns}

    assert columns["title"] == Column("title", "text", is_nullable=False)
    assert columns["description"].is_nullable


def test_partitions_are_hidden(tables: dict[str, Table]) -> None:
    assert "payment" in tables
    assert not [name for name in tables if name.startswith("payment_")]


def test_read_only_role_sees_the_same_schema(db_conn: psycopg.Connection) -> None:
    """The agent will connect as a read-only role, which must still see the foreign keys."""
    as_admin = introspect(db_conn)

    # The db_conn fixture rolls this back, so the role never really exists.
    db_conn.execute("CREATE ROLE t2q_test_reader")
    db_conn.execute("GRANT USAGE ON SCHEMA public TO t2q_test_reader")
    db_conn.execute("GRANT SELECT ON ALL TABLES IN SCHEMA public TO t2q_test_reader")
    db_conn.execute("SET LOCAL ROLE t2q_test_reader")

    assert introspect(db_conn) == as_admin


def test_reads_column_comments(db_conn: psycopg.Connection) -> None:
    db_conn.execute("COMMENT ON COLUMN film.title IS 'Name of the film'")  # rolled back

    film = next(table for table in introspect(db_conn) if table.name == "film")

    assert next(c.comment for c in film.columns if c.name == "title") == "Name of the film"
