"""
Embedding module for BVRITH College FAQ Chatbot.

Generates embeddings using OpenAI's text-embedding-3-small model.
"""

from langchain_openai import OpenAIEmbeddings
from backend.config import config
from backend.logger import logger


def get_embedding_function() -> OpenAIEmbeddings:
    """
    Get the embedding function configured for the application.

    Uses text-embedding-3-small model via OpenAI (OpenRouter).

    Returns:
        Configured OpenAIEmbeddings instance.
    """
    logger.info(f"Initializing embedding model: {config.EMBEDDING_MODEL}")

    embeddings = OpenAIEmbeddings(
        model=config.EMBEDDING_MODEL,
        openai_api_key=config.OPENROUTER_API_KEY,
        openai_api_base=config.LLM_BASE_URL,
    )

    return embeddings