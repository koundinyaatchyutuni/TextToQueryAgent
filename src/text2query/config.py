"""Typed application settings loaded from environment variables.

TODO(S0-T04): Create a pydantic-settings BaseSettings class with:
    - database_url (SecretStr), db_pool_min/max
    - anthropic_model (default "claude-opus-5-5"), llm_timeout_s, llm_max_retries
    - max_rows, statement_timeout_ms, max_attempts, max_tool_iterations
    - log_level, environment (dev/staging/prod)
TODO(S0-T04): Expose a cached get_settings() function (think: functools.lru_cache).
Hint: never read os.environ anywhere else in the codebase.
"""
