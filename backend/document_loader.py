"""
Document Loader module for BVRITH College FAQ Chatbot.

Loads the knowledge base DOCX document and extracts text content.
"""

import os
from typing import List
from langchain_community.document_loaders import Docx2txtLoader
from langchain_core.documents import Document
from backend.config import config
from backend.logger import logger


def load_knowledge_base() -> List[Document]:
    """
    Load the knowledge base DOCX file.

    Uses Docx2txtLoader to extract text from the DOCX file.
    The file path is determined from the application configuration.

    Returns:
        List of Document objects with extracted text content.

    Raises:
        FileNotFoundError: If the knowledge base file does not exist.
    """
    kb_path = config.knowledge_base_path

    if not os.path.exists(kb_path):
        logger.error(f"Knowledge base file not found: {kb_path}")
        raise FileNotFoundError(f"Knowledge base file not found: {kb_path}")

    logger.info(f"Loading knowledge base from: {kb_path}")
    loader = Docx2txtLoader(kb_path)
    documents = loader.load()
    logger.info(f"Loaded {len(documents)} document(s) from knowledge base")

    return documents