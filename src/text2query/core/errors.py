"""Domain exceptions and their HTTP mapping.

TODO(S2-T06): base error class + UnsafeQueryError, QueryTimeoutError, LLMUnavailableError, ...
TODO(S2-T06): each has a stable error code and a safe, user-facing message
    (no stack traces, no raw DB errors).
"""
