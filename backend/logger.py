"""
Logging module for BVRITH College FAQ Chatbot.

Provides application-wide logging configuration.
"""

import logging
import os
from datetime import datetime
from backend.config import config


def setup_logger() -> logging.Logger:
    """
    Set up and configure the application logger.

    Creates a logger instance with both file and console handlers.
    Logs are written to the configured log directory.

    Returns:
        Configured logger instance.
    """
    logger = logging.getLogger("bvrith_chatbot")
    logger.setLevel(logging.INFO)

    # Avoid duplicate handlers if logger already configured
    if logger.handlers:
        return logger

    # Ensure log directory exists
    os.makedirs(config.log_path, exist_ok=True)

    # File handler
    log_filename = datetime.now().strftime("chatbot_%Y%m%d.log")
    log_filepath = os.path.join(config.log_path, log_filename)
    file_handler = logging.FileHandler(log_filepath, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # Formatter
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


logger = setup_logger()