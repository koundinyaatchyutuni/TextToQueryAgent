"""Read the database structure.

TODO(S5-T07): exclude denied (PII) columns from the rendered text.
"""

import hashlib
from collections import defaultdict
from dataclasses import dataclass

import psycopg

# These use pg_catalog because information_schema hides foreign keys from read-only roles.
# "NOT c.relispartition" skips partitions, which only repeat their parent table.

# One row per column: table, column, type, nullable, comment
COLUMNS_SQL = """
SELECT c.relname, a.attname, format_type(a.atttypid, a.atttypmod),
       NOT a.attnotnull, col_description(c.oid, a.attnum)
FROM pg_class c
JOIN pg_namespace n ON n.oid = c.relnamespace
JOIN pg_attribute a ON a.attrelid = c.oid
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND NOT c.relispartition
  AND a.attnum > 0 AND NOT a.attisdropped
ORDER BY c.relname, a.attnum
"""

# One row per key: table, 'p' (primary) or 'f' (foreign), columns, target table, target columns
KEYS_SQL = """
SELECT c.relname, con.contype,
  ARRAY(SELECT a.attname::text FROM unnest(con.conkey) WITH ORDINALITY k(num, pos)
        JOIN pg_attribute a ON a.attrelid = con.conrelid AND a.attnum = k.num ORDER BY k.pos),
  target.relname,
  ARRAY(SELECT a.attname::text FROM unnest(con.confkey) WITH ORDINALITY k(num, pos)
        JOIN pg_attribute a ON a.attrelid = con.confrelid AND a.attnum = k.num ORDER BY k.pos)
FROM pg_constraint con
JOIN pg_class c ON c.oid = con.conrelid
JOIN pg_namespace n ON n.oid = c.relnamespace
LEFT JOIN pg_class target ON target.oid = con.confrelid
WHERE n.nspname = 'public' AND con.contype IN ('p', 'f') AND NOT c.relispartition
ORDER BY c.relname, con.contype, con.conname
"""


@dataclass(frozen=True)
class Column:
    """A column in a table."""

    name: str
    data_type: str
    is_nullable: bool
    comment: str | None = None


@dataclass(frozen=True)
class ForeignKey:
    """A link from one table's columns to another table's columns."""

    columns: tuple[str, ...]
    referenced_table: str
    referenced_columns: tuple[str, ...]


@dataclass(frozen=True)
class Table:
    """A table with its columns and keys."""

    name: str
    columns: tuple[Column, ...]
    primary_key: tuple[str, ...]
    foreign_keys: tuple[ForeignKey, ...]


def introspect(conn: psycopg.Connection) -> list[Table]:
    """Read every table in the public schema, with its columns and keys."""
    columns: defaultdict[str, list[Column]] = defaultdict(list)
    for table, name, data_type, nullable, comment in conn.execute(COLUMNS_SQL):
        columns[table].append(
            Column(name=name, data_type=data_type, is_nullable=nullable, comment=comment)
        )

    primary_keys: dict[str, tuple[str, ...]] = {}
    foreign_keys: defaultdict[str, list[ForeignKey]] = defaultdict(list)
    for table, kind, cols, target, target_cols in conn.execute(KEYS_SQL):
        if kind == "p":
            primary_keys[table] = tuple(cols)
        else:
            foreign_keys[table].append(
                ForeignKey(
                    columns=tuple(cols),
                    referenced_table=target,
                    referenced_columns=tuple(target_cols),
                )
            )

    return [
        Table(
            name=table,
            columns=tuple(table_columns),
            primary_key=primary_keys.get(table, ()),  # a table may have no primary key
            foreign_keys=tuple(foreign_keys[table]),
        )
        for table, table_columns in columns.items()
    ]


def render_schema_text(tables: list[Table]) -> str:
    """Describe the tables as short text for the prompt."""
    lines: list[str] = []
    for table in tables:
        columns = ", ".join(f"{column.name} {column.data_type}" for column in table.columns)
        lines.append(f"{table.name}({columns})")
        if table.primary_key:
            lines.append(f"  PK ({', '.join(table.primary_key)})")
        for fk in table.foreign_keys:
            source = ", ".join(fk.columns)
            target = ", ".join(fk.referenced_columns)
            lines.append(f"  FK ({source}) -> {fk.referenced_table}({target})")
        for column in table.columns:
            if column.comment:
                lines.append(f"  {column.name}: {column.comment}")

    return "\n".join(lines)


def schema_version(tables: list[Table]) -> str:
    """Return a short fingerprint that changes when the schema text changes."""
    text = render_schema_text(tables)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


@dataclass(frozen=True)
class Schema:
    """Everything the agent needs to know about the database structure."""

    tables: tuple[Table, ...]
    text: str
    version: str


class SchemaCache:
    """Reads the schema once, then reuses it."""

    def __init__(self) -> None:
        self._schema: Schema | None = None  # nothing read yet

    def get(self, conn: psycopg.Connection, refresh: bool = False) -> Schema:
        """Return the saved schema, reading it first if needed or if refresh is True."""
        if self._schema is None or refresh:
            tables = introspect(conn)
            self._schema = Schema(
                tables=tuple(tables),
                text=render_schema_text(tables),
                version=schema_version(tables),
            )
        return self._schema


if __name__ == "__main__":
    from text2query.config import get_settings

    with psycopg.connect(get_settings().database_url.get_secret_value()) as conn:
        schema = SchemaCache().get(conn)
        print(schema.text)
        print(schema.version)
