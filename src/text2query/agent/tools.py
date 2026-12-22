"""Tool definitions (JSON schemas) + handlers for the agent loop.

TODO(S3-T02): define list_tables, describe_tables, get_sample_values, run_sql.
TODO(S3-T03): one plain function per tool, unit-testable without the LLM.
Rule: run_sql MUST call sql.validator before sql.executor. No exceptions.
"""
