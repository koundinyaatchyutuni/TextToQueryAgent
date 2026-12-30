"""Tests for the schema cache. A fake introspect() stands in for the database."""

from typing import Any
from unittest.mock import Mock

import pytest

from text2query.schema import introspector
from text2query.schema.introspector import Column, SchemaCache, Table

OLD = [Table("log", (Column("message", "text", is_nullable=True),), (), ())]
NEW = [Table("event", (Column("message", "text", is_nullable=True),), (), ())]


@pytest.fixture
def fake_introspect(monkeypatch: pytest.MonkeyPatch) -> Mock:
    """The database has the OLD schema on the first read, and the NEW one after that."""
    fake = Mock(side_effect=[OLD, NEW])
    monkeypatch.setattr(introspector, "introspect", fake)
    return fake


def test_schema_is_read_once_then_reused(fake_introspect: Mock) -> None:
    cache = SchemaCache()
    conn: Any = object()

    first = cache.get(conn)
    second = cache.get(conn)

    assert second is first
    assert first.tables == tuple(OLD)
    assert first.text == "log(message text)"
    fake_introspect.assert_called_once_with(conn)


def test_refresh_reads_the_schema_again(fake_introspect: Mock) -> None:
    cache = SchemaCache()
    conn: Any = object()

    old = cache.get(conn)
    new = cache.get(conn, refresh=True)

    assert new.text == "event(message text)"
    assert new.version != old.version
    assert cache.get(conn) is new  # the refreshed copy replaces the old one
    assert fake_introspect.call_count == 2
