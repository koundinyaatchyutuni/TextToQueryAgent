"""Thin wrapper around the Anthropic Python SDK.

TODO(S0-T07): learn the SDK in scripts/hello_claude.py first.
TODO(S1-T06): LLMClient class: model/timeouts/retries from settings; one method to send messages.
TODO(S1-T06): record usage (input/output/cache tokens) for every call.
TODO(S3-T04): support tools + return the full response (the orchestrator needs stop_reason + content blocks).
Read the SDK docs for typed errors and built-in retries before writing anything.
"""
