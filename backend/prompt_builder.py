"""
Prompt Builder module for BVRITH College FAQ Chatbot.

Constructs grounded prompts by combining ground prompt, retrieved context,
conversation history, and user question.
"""

import os
from typing import List, Tuple
from langchain_core.documents import Document
from backend.config import config


def load_ground_prompt() -> str:
    """
    Load the ground prompt from GROUND_PROMPT.md file.

    Returns:
        The ground prompt text.
    """
    prompt_path = os.path.join(config.ROOT_DIR, "GROUND_PROMPT.md")
    if os.path.exists(prompt_path):
        with open(prompt_path, "r", encoding="utf-8") as f:
            content = f.read()
        return content
    return ""


def build_prompt(
    question: str,
    retrieved_chunks: List[Tuple[Document, float]],
    chat_history: List[dict],
) -> str:
    """
    Build a grounded prompt for the LLM.

    Combines:
    - Ground prompt (system instructions)
    - Retrieved context
    - Conversation history
    - User question

    Args:
        question: The user's current question.
        retrieved_chunks: List of (Document, score) from retriever.
        chat_history: List of previous exchanges [{"role": ..., "content": ...}].

    Returns:
        The complete prompt string to send to the LLM.
    """
    ground_prompt = load_ground_prompt()

    # Format context from retrieved chunks
    context_parts = []
    for i, (doc, score) in enumerate(retrieved_chunks, 1):
        section = doc.metadata.get("section", "Unknown")
        source = doc.metadata.get("source_file", "bvrith.docx")
        chunk_id = doc.metadata.get("chunk_id", f"chunk_{i}")
        text = doc.page_content.strip()
        context_parts.append(
            f"[Chunk {chunk_id}] [Section: {section}] [Source: {source}]\n{text}"
        )
    context = "\n\n".join(context_parts) if context_parts else "No relevant information found."

    # Format chat history
    history_parts = []
    for exchange in chat_history[-6:]:  # Last 3 exchanges (6 messages)
        role = exchange.get("role", "user")
        content = exchange.get("content", "")
        prefix = "User" if role == "user" else "Assistant"
        history_parts.append(f"{prefix}: {content}")
    chat_history_str = "\n".join(history_parts)

    # Build final prompt by replacing placeholders
    prompt = ground_prompt.replace("{context}", context)
    prompt = prompt.replace("{chat_history}", chat_history_str)
    prompt = prompt.replace("{question}", question)

    return prompt