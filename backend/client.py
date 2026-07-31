from openai import OpenAI

from backend.config import config


def get_client() -> OpenAI:
    """
    Create and return the OpenRouter client.
    """

    return OpenAI(
        api_key=config.OPENROUTER_API_KEY,
        base_url=config.OPENROUTER_BASE_URL,
    )