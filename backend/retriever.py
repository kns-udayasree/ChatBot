"""
Retrieval module for BVRITH College FAQ Chatbot.

Performs semantic search against ChromaDB to retrieve relevant document chunks.
"""

from typing import List, Tuple
from langchain_chroma import Chroma
from langchain_core.documents import Document
from backend.config import config
from backend.logger import logger


def retrieve_chunks(
    query: str,
    vector_store: Chroma,
    top_k: int = None,
) -> List[Tuple[Document, float]]:
    """
    Retrieve the most relevant document chunks for a query.

    Performs semantic similarity search and returns chunks with scores.

    Args:
        query: The user's question.
        vector_store: ChromaDB vector store instance.
        top_k: Number of chunks to retrieve (defaults to config value).

    Returns:
        List of (Document, score) tuples sorted by relevance.
    """
    if top_k is None:
        top_k = config.TOP_K

    logger.info(f"Retrieving top {top_k} chunks for query: {query[:50]}...")

    try:
        results = vector_store.similarity_search_with_score(
            query,
            k=top_k,
        )
        logger.info(f"Retrieved {len(results)} chunks")
        return results
    except Exception as e:
        logger.error(f"Retrieval failed: {e}")
        return []