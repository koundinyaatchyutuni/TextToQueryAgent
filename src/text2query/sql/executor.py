"""Execute validated SQL safely.

TODO(S2-T04): run inside a read-only transaction with statement_timeout; fetch at most max_rows.
TODO(S2-T04): convert Decimal/date/UUID values to JSON-safe types;
    return columns, rows, truncated, duration_ms.
TODO(S2-T06): map DB errors to domain errors from core.errors.
"""
