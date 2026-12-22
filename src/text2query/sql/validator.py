"""SQL safety validator (AST-based, using sqlglot). THE most important file.

TODO(S2-T03): validate(sql, allowed_tables, max_rows) returns ValidationResult(ok, sql, reasons)
    - exactly one statement; SELECT only (CTEs ok, data-modifying CTEs not)
    - only allowlisted tables; no system schemas
    - no dangerous functions (pg_sleep, pg_read_file, dblink, set_config, ...)
    - no SELECT INTO / FOR UPDATE / COPY
    - inject or cap LIMIT
TODO(S5-T07): reject denied (PII) columns.
Never use regex on the SQL string for safety decisions.
"""
