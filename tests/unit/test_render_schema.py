"""Tests for turning the schema into prompt text. No database needed."""

from text2query.schema.introspector import (
    Column,
    ForeignKey,
    Table,
    render_schema_text,
    schema_version,
)


def test_render_shows_columns_and_keys() -> None:
    film_actor = Table(
        name="film_actor",
        columns=(
            Column("actor_id", "integer", is_nullable=False),
            Column("film_id", "integer", is_nullable=False),
        ),
        primary_key=("actor_id", "film_id"),
        foreign_keys=(
            ForeignKey(("actor_id",), "actor", ("actor_id",)),
            ForeignKey(("film_id",), "film", ("film_id",)),
        ),
    )

    assert render_schema_text([film_actor]) == (
        "film_actor(actor_id integer, film_id integer)\n"
        "  PK (actor_id, film_id)\n"
        "  FK (actor_id) -> actor(actor_id)\n"
        "  FK (film_id) -> film(film_id)"
    )


def test_render_leaves_out_missing_keys() -> None:
    log = Table("log", (Column("message", "text", is_nullable=True),), (), ())

    assert render_schema_text([log, log]) == "log(message text)\nlog(message text)"


def test_render_shows_column_comments_after_the_table() -> None:
    orders = Table(
        name="orders",
        columns=(
            Column("id", "integer", is_nullable=False),
            Column("amt", "numeric", is_nullable=False, comment="Total in USD, including tax"),
        ),
        primary_key=("id",),
        foreign_keys=(),
    )

    assert render_schema_text([orders]) == (
        "orders(id integer, amt numeric)\n  PK (id)\n  amt: Total in USD, including tax"
    )


def test_schema_version_changes_only_when_the_schema_does() -> None:
    message = Column("message", "text", is_nullable=True)
    level = Column("level", "integer", is_nullable=True)
    before = [Table("log", (message,), (), ())]
    same = [Table("log", (message,), (), ())]
    after = [Table("log", (message, level), (), ())]

    assert schema_version(before) == schema_version(same)
    assert schema_version(before) != schema_version(after)
