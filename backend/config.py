"""
Configuration module for BVRITH College FAQ Chatbot.

Loads environment variables and provides configurable parameters.
All configurable values are centralized here.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Centralized configuration for the chatbot application."""

    # Project root directory, used for all relative file paths.
    ROOT_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # API Keys
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY", "")

    # LLM Configuration
    LLM_MODEL: str = "gpt-4o-mini"
    LLM_BASE_URL: str = "https://openrouter.ai/api/v1"
    TEMPERATURE: float = 0.3
    MAX_RESPONSE_TOKENS: int = 1024

    # Embedding Model
    EMBEDDING_MODEL: str = "text-embedding-3-small"

    # Chunking Configuration
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200

    # Retrieval Configuration
    TOP_K: int = 5

    # File Paths
    KNOWLEDGE_BASE_DIR: str = "knowledge_base"
    KNOWLEDGE_BASE_FILE: str = "bvrith.docx"
    VECTOR_DB_DIR: str = "vector_db"
    LOG_DIR: str = "logs"
    EVALUATION_DIR: str = "evaluation"
    EVALUATION_REPORTS_DIR: str = os.path.join(EVALUATION_DIR, "reports")

    # Website
    OFFICIAL_WEBSITE_URL: str = "https://bvrithyderabad.edu.in/"

    @property
    def knowledge_base_path(self) -> str:
        """Get the full path to the knowledge base DOCX file."""
        return os.path.join(self.ROOT_DIR, self.KNOWLEDGE_BASE_DIR, self.KNOWLEDGE_BASE_FILE)

    @property
    def vector_db_path(self) -> str:
        """Get the full path to the vector database directory."""
        return os.path.join(self.ROOT_DIR, self.VECTOR_DB_DIR)

    @property
    def log_path(self) -> str:
        """Get the full path to the logs directory."""
        return os.path.join(self.ROOT_DIR, self.LOG_DIR)


config = Config()