"""Database connection pool (psycopg_pool).

TODO(S1-T04): create/open/close an async connection pool from settings.
TODO(S2-T02): the app must connect as the read-only role t2q_reader.
Question to answer in a comment: why a pool instead of a connection per request?
"""
