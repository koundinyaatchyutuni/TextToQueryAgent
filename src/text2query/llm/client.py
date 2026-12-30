"""Thin wrapper around the Google Gen AI Python SDK (google-genai).

TODO(S3-T04): support tools + return the full response (the orchestrator needs its steps + status).
"""

import logging
from dataclasses import dataclass
from typing import Any

from google import genai
from google.genai import types
from google.genai.interactions import Interaction
from pydantic import BaseModel

from text2query.config import Settings

logger = logging.getLogger(__name__)


def build_genai_client(settings: Settings) -> genai.Client:
    """Create the real Gemini client, with the timeout and retries from settings."""
    return genai.Client(
        api_key=settings.gemini_api_key.get_secret_value(),
        http_options=types.HttpOptions(
            timeout=int(settings.llm_timeout_s * 1000),  # the SDK wants milliseconds
            retry_options=types.HttpRetryOptions(
                attempts=settings.llm_max_retries + 1,  # the first try counts as an attempt
            ),
        ),
    )


@dataclass(frozen=True)
class LLMUsage:
    input_tokens: int
    output_tokens: int
    thought_tokens: int
    cached_tokens: int


@dataclass(frozen=True)
class LLMResponse:
    text: str
    usage: LLMUsage


class LLMClient:
    """Sends requests to Gemini, so other modules never use the SDK directly."""

    def __init__(self, client: genai.Client, model: str) -> None:
        self.client = client
        self.model = model

    def record_usage(self, response: Interaction) -> LLMUsage:
        """Log and return the token counts, using 0 for any that Gemini leaves out."""
        usage = response.usage
        if usage is None:
            return LLMUsage(0, 0, 0, 0)
        result = LLMUsage(
            input_tokens=usage.total_input_tokens or 0,
            output_tokens=usage.total_output_tokens or 0,
            thought_tokens=usage.total_thought_tokens or 0,
            cached_tokens=usage.total_cached_tokens or 0,
        )
        logger.info("Gemini call: model=%s usage=%s", self.model, result)
        return result

    async def interact(
        self,
        query: str,
        system: str | None = None,
        output_model: type[BaseModel] | None = None,
    ) -> LLMResponse:
        """Send one question to Gemini and return its answer and token usage.

        system: the rules Gemini must follow, kept apart from the question.
        output_model: if given, the answer is JSON text in the shape of this model.
        """
        options: dict[str, Any] = {}
        if system is not None:
            options["system_instruction"] = system
        if output_model is not None:
            options["response_format"] = {
                "type": "text",
                "mime_type": "application/json",
                "schema": output_model.model_json_schema(),
            }

        response = await self.client.aio.interactions.create(
            model=self.model, input=query, **options
        )
        if not isinstance(response, Interaction):
            raise TypeError("Expected a full response, not a stream")
        usage = self.record_usage(response)
        return LLMResponse(text=response.output_text or "", usage=usage)
