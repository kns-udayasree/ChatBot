"""
Vector Store module for BVRITH College FAQ Chatbot.

Manages ChromaDB persistent vector database operations.
"""

import os
from typing import List, Optional
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from backend.config import config
from backend.logger import logger


def get_vector_store(embeddings: OpenAIEmbeddings) -> Optional[Chroma]:
    """
    Get or create the persistent ChromaDB vector store.

    If a persistent database exists, load it.
    Otherwise, return None so the caller can create a new one.

    Args:
        embeddings: The embedding function to use.

    Returns:
        Chroma vector store instance or None if not found.
    """
    persist_dir = config.vector_db_path

    if os.path.exists(persist_dir) and os.listdir(persist_dir):
        logger.info(f"Loading existing ChromaDB from: {persist_dir}")
        try:
            vector_store = Chroma(
                persist_directory=persist_dir,
                embedding_function=embeddings,
            )
            logger.info("ChromaDB loaded successfully")
            return vector_store
        except Exception as e:
            logger.error(f"Failed to load ChromaDB: {e}")
            return None

    logger.info("No existing ChromaDB found")
    return None


def create_vector_store(
    documents: List[Document],
    embeddings: OpenAIEmbeddings,
) -> Chroma:
    """
    Create a new ChromaDB vector store from documents.

    Args:
        documents: List of chunked Document objects.
        embeddings: The embedding function to use.

    Returns:
        Newly created Chroma vector store instance.
    """
    persist_dir = config.vector_db_path
    os.makedirs(persist_dir, exist_ok=True)

    logger.info(f"Creating new ChromaDB at: {persist_dir} with {len(documents)} documents")

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=persist_dir,
    )

    logger.info("ChromaDB created and persisted successfully")
    return vector_store


def delete_vector_store() -> bool:
    """
    Delete the existing ChromaDB vector store.

    Used during knowledge base refresh.

    Returns:
        True if deletion was successful, False otherwise.
    """
    persist_dir = config.vector_db_path

    if not os.path.exists(persist_dir):
        logger.warning(f"ChromaDB directory does not exist: {persist_dir}")
        return True

    try:
        import shutil
        shutil.rmtree(persist_dir)
        logger.info(f"Deleted ChromaDB directory: {persist_dir}")
        return True
    except Exception as e:
        logger.error(f"Failed to delete ChromaDB: {e}")
        return False