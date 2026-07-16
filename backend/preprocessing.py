"""
Text Preprocessing module for BVRITH College FAQ Chatbot.

Cleans and prepares extracted document text for chunking.
"""

import re
from typing import List
from langchain_core.documents import Document
from backend.logger import logger


def preprocess_documents(documents: List[Document]) -> List[Document]:
    """
    Preprocess extracted documents by cleaning and normalizing text.

    Performs:
    - Remove empty paragraphs/lines
    - Normalize whitespace
    - Remove duplicate paragraphs
    - Preserve headings and structure

    Args:
        documents: List of raw Document objects from the loader.

    Returns:
        List of cleaned Document objects ready for chunking.
    """
    logger.info(f"Preprocessing {len(documents)} document(s)")

    cleaned_documents = []
    seen_paragraphs: set = set()

    for doc in documents:
        text = doc.page_content

        # Split into lines/paragraphs
        paragraphs = text.split("\n")

        cleaned_paragraphs = []
        for para in paragraphs:
            stripped = para.strip()

            # Skip empty lines
            if not stripped:
                continue

            # Normalize whitespace
            normalized = re.sub(r"\s+", " ", stripped)

            # Skip duplicates
            if normalized.lower() in seen_paragraphs:
                continue

            seen_paragraphs.add(normalized.lower())
            cleaned_paragraphs.append(normalized)

        # Reconstruct text
        cleaned_text = "\n".join(cleaned_paragraphs)
        cleaned_doc = Document(
            page_content=cleaned_text,
            metadata=doc.metadata,
        )
        cleaned_documents.append(cleaned_doc)

    logger.info(f"Preprocessing complete. Output: {len(cleaned_documents)} document(s)")
    return cleaned_documents