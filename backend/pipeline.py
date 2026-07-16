"""
Pipeline module for BVRITH College FAQ Chatbot.

Orchestrates the RAG pipeline: loading, preprocessing, chunking, embedding,
vector store creation, retrieval, and response generation.
"""

import os
import time
from typing import List, Optional, Tuple
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

from backend.config import config
from backend.logger import logger
from backend.document_loader import load_knowledge_base
from backend.preprocessing import preprocess_documents
from backend.chunker import chunk_documents
from backend.embeddings import get_embedding_function
from backend.vector_store import get_vector_store, create_vector_store, delete_vector_store
from backend.retriever import retrieve_chunks
from backend.prompt_builder import build_prompt
from backend.generator import is_greeting, get_greeting_response, generate_response


class RAGPipeline:
    """
    RAG Pipeline that manages the entire retrieval-augmented generation flow.

    Manages initialization of the vector store, retrieval, and generation.
    """

    def __init__(self):
        """Initialize the RAG pipeline."""
        self.embeddings: Optional[OpenAIEmbeddings] = None
        self.vector_store: Optional[Chroma] = None
        self.initialized: bool = False
        self.chunk_count: int = 0
        self.last_error: Optional[str] = None
        self._initialize()

    def _initialize(self) -> None:
        """Initialize embeddings and vector store."""
        logger.info("Initializing RAG Pipeline...")
        start_time = time.time()

        # Initialize embeddings
        self.embeddings = get_embedding_function()

        # Try to load existing vector store
        self.vector_store = get_vector_store(self.embeddings)

        if self.vector_store is not None:
            self.initialized = True
            logger.info(f"Pipeline initialized in {time.time() - start_time:.2f}s")
            return

        # No existing vector store - build from DOCX
        logger.info("No vector store found. Building from knowledge base...")
        self._build_vector_store()

        elapsed = time.time() - start_time
        logger.info(f"Pipeline fully initialized in {elapsed:.2f}s")

    def _build_vector_store(self) -> None:
        """Build the vector store from the knowledge base DOCX."""
        try:
            # Load
            docs = load_knowledge_base()

            # Preprocess
            cleaned = preprocess_documents(docs)

            # Chunk
            chunks = chunk_documents(cleaned)
            self.chunk_count = len(chunks)

            # Create vector store
            self.vector_store = create_vector_store(chunks, self.embeddings)
            self.initialized = True

        except FileNotFoundError as e:
            self.last_error = str(e)
            logger.error(f"Knowledge base not found: {e}")
            self.initialized = False
        except Exception as e:
            self.last_error = str(e)
            logger.error(f"Failed to build vector store: {e}")
            self.initialized = False

    def get_status(self) -> dict:
        """
        Get the current status of the pipeline.

        Returns:
            Dictionary with status information.
        """
        status = {
            "initialized": self.initialized,
            "vector_db_exists": self.vector_store is not None,
            "embedding_model": config.EMBEDDING_MODEL,
            "chunk_size": config.CHUNK_SIZE,
            "chunk_overlap": config.CHUNK_OVERLAP,
            "top_k": config.TOP_K,
            "llm_model": config.LLM_MODEL,
            "knowledge_base_exists": os.path.exists(config.knowledge_base_path),
            "knowledge_base_path": config.knowledge_base_path,
            "vector_db_path": config.vector_db_path,
            "pipeline_error": self.last_error,
            "cwd": os.getcwd(),
            "root_dir": config.ROOT_DIR,
        }
        if hasattr(self, 'chunk_count') and self.chunk_count:
            status["chunk_count"] = self.chunk_count
        return status

    def answer_question(
        self,
        question: str,
        chat_history: List[dict],
    ) -> dict:
        """
        Answer a user question using the RAG pipeline.

        Args:
            question: The user's question.
            chat_history: Conversation history.

        Returns:
            Dictionary with:
                - "response": The answer text.
                - "citations": List of citations.
                - "latency": Response time in seconds.
                - "is_greeting": Whether it was a greeting.
                - "error": Error message if any.
        """
        start_time = time.time()

        # Check for greeting
        if is_greeting(question):
            elapsed = time.time() - start_time
            return {
                "response": get_greeting_response(),
                "citations": [],
                "latency": elapsed,
                "is_greeting": True,
                "error": None,
            }

        if not self.initialized or self.vector_store is None:
            elapsed = time.time() - start_time
            return {
                "response": "I'm sorry, the knowledge base is not yet initialized. Please try again later.",
                "citations": [],
                "latency": elapsed,
                "is_greeting": False,
                "error": "Pipeline not initialized",
            }

        try:
            # Retrieve relevant chunks
            chunks_with_scores = retrieve_chunks(question, self.vector_store)

            if not chunks_with_scores:
                elapsed = time.time() - start_time
                refusal = (
                    "I couldn't find this information in the official BVRITH knowledge base.\n\n"
                    "For the most up-to-date information, please refer to the official BVRITH website "
                    "or contact the college administration."
                )
                return {
                    "response": refusal,
                    "citations": [],
                    "latency": elapsed,
                    "is_greeting": False,
                    "error": None,
                }

            # Build prompt
            prompt = build_prompt(question, chunks_with_scores, chat_history)

            # Generate response
            response_text = generate_response(prompt)

            if response_text is None:
                elapsed = time.time() - start_time
                return {
                    "response": "I'm sorry, I encountered an error while generating a response. Please try again.",
                    "citations": [],
                    "latency": elapsed,
                    "is_greeting": False,
                    "error": "Generation failed",
                }

            # Extract citations from response or chunks
            citations = []
            for doc, score in chunks_with_scores:
                section = doc.metadata.get("section", "Unknown")
                source = doc.metadata.get("source_file", "bvrith.docx")
                citations.append(f"[{section}, {source}]")

            elapsed = time.time() - start_time
            return {
                "response": response_text,
                "citations": citations,
                "latency": elapsed,
                "is_greeting": False,
                "error": None,
            }

        except Exception as e:
            logger.error(f"Error answering question: {e}")
            elapsed = time.time() - start_time
            return {
                "response": "I'm sorry, an unexpected error occurred. Please try again.",
                "citations": [],
                "latency": elapsed,
                "is_greeting": False,
                "error": str(e),
            }

    def refresh(self) -> bool:
        """
        Refresh the knowledge base.

        Deletes existing vector store and rebuilds from scratch.

        Returns:
            True if refresh was successful, False otherwise.
        """
        logger.info("Starting knowledge base refresh...")
        try:
            # Delete existing vector store
            if self.vector_store is not None:
                delete_vector_store()
                self.vector_store = None
                self.initialized = False

            # Rebuild
            self._build_vector_store()
            return self.initialized

        except Exception as e:
            logger.error(f"Refresh failed: {e}")
            return False