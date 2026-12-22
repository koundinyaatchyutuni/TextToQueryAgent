"""Read the database structure.

TODO(S1-T05): dataclasses/pydantic models: Table, Column, ForeignKey.
TODO(S1-T05): introspect(conn) using information_schema + pg_catalog (incl. column comments).
TODO(S1-T05): render_schema_text(tables) for a compact DDL-like text for prompts.
TODO(S1-T05): schema_version() for a stable hash of the schema (used for caching later).
TODO(S5-T07): exclude denied (PII) columns from the rendered text.
"""
