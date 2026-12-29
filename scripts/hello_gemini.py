"""Ask Gemini one question and print the answer and token usage."""

from google import genai

from text2query.config import get_settings


def main() -> None:
    settings = get_settings()
    client = genai.Client(api_key=settings.gemini_api_key.get_secret_value())

    interaction = client.interactions.create(
        model=settings.gemini_model,
        input="Write a PostgreSQL query to find the 5 most rented films.",
    )

    print(interaction.output_text)
    print(f"Input tokens: {interaction.usage.total_input_tokens}")
    print(f"Output tokens: {interaction.usage.total_output_tokens}")


if __name__ == "__main__":
    main()
