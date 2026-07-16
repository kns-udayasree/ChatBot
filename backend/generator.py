"""
Response Generator module for BVRITH College FAQ Chatbot.

Generates grounded responses using an LLM via OpenRouter.
"""

import re
import time
from typing import List, Optional
from openai import OpenAI
from backend.config import config
from backend.logger import logger


# Greeting patterns
GREETING_PATTERNS = [
    r"^(hi|hello|hey|good morning|good afternoon|good evening)\s*[!\.]?\s*$",
    r"^(hi|hello|hey|good morning|good afternoon|good evening)[,]\s*(there|everyone|bot)?\s*[!\.]?\s*$",
]

GREETING_RESPONSE = (
    "Hello! Welcome to the BVRITH College Information Assistant. "
    "I'm here to help answer your questions about BVRITH. How may I assist you today?"
)


def is_greeting(message: str) -> bool:
    """
    Check if the user message is a greeting.

    Args:
        message: The user's input message.

    Returns:
        True if the message is a greeting, False otherwise.
    """
    clean = message.strip().lower()
    for pattern in GREETING_PATTERNS:
        if re.match(pattern, clean):
            return True
    return False


def get_greeting_response() -> str:
    """
    Get the greeting response message.

    Returns:
        Greeting response string.
    """
    return GREETING_RESPONSE


def generate_response(prompt: str) -> Optional[str]:
    """
    Generate a response from the LLM using the provided prompt.

    Args:
        prompt: The complete grounded prompt with context.

    Returns:
        Generated response text, or None if generation failed.
    """
    if not config.OPENROUTER_API_KEY:
        logger.error("OpenRouter API key is not configured")
        return None

    logger.info("Generating LLM response...")
    start_time = time.time()

    try:
        client = OpenAI(
            base_url=config.LLM_BASE_URL,
            api_key=config.OPENROUTER_API_KEY,
        )

        response = client.chat.completions.create(
            model=config.LLM_MODEL,
            messages=[
                {"role": "system", "content": prompt},
            ],
            temperature=config.TEMPERATURE,
            max_tokens=config.MAX_RESPONSE_TOKENS,
        )

        elapsed = time.time() - start_time
        logger.info(f"LLM response generated in {elapsed:.2f}s")

        content = response.choices[0].message.content
        return content

    except Exception as e:
        logger.error(f"LLM response generation failed: {e}")
        return None