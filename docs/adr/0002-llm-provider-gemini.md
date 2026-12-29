# ADR-0002: Use Gemini as the LLM provider

- **Status:** Accepted
- **Date:** 2026-12-28
- **Supersedes:** the LLM choice in [ADR-0001](0001-tech-stack.md)

## Context
This is a learning project with no budget for API calls. ADR-0001 chose Claude, whose API is pay-as-you-go. We need a
model with a free tier that supports function calling and structured output.

## Decision
Use the Gemini API through the official `google-genai` SDK. The default model is `gemini-helium`, configurable with
`GEMINI_MODEL`. Use the Interactions API (`client.interactions.create`), which Google's current docs are built around.

## Alternatives considered
| Option | Pros | Cons |
|---|---|---|
| Claude API | The original choice in ADR-0001 | No dependable free tier |
| Gemini API | Free tier; function calling and structured output | Rate limits; free-tier content is used to improve Google's products |

## Consequences
- **Easier:** development costs nothing while the project stays on the free tier with no billing account linked.
- **Privacy:** never send real customer data or secrets on the free tier. The Pagila sample data is fictional, so it is fine.
- **Rate limits:** expect 429 errors. Check the project's quota in Google AI Studio before the Sprint 4 evals, and run them
  in small batches if needed.
- **Portability:** only `llm/client.py` may import the SDK, so changing provider again stays cheap.
- **Revisit** if the free tier changes, or before using real data.

Sources: [pricing](https://aistudio.google.com/docs/pricing), [rate limits](https://aistudio.google.com/docs/rate-limits)
