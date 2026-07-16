"""
Document Chunking module for BVRITH College FAQ Chatbot.

Splits documents into semantically meaningful chunks for embedding and retrieval.
"""

from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from backend.config import config
from backend.logger import logger


def chunk_documents(documents: List[Document], source_file: str = "bvrith.docx") -> List[Document]:
    """
    Split documents into chunks using RecursiveCharacterTextSplitter.

    Each chunk preserves metadata including source filename, section heading,
    and chunk ID.

    Args:
        documents: List of preprocessed Document objects.
        source_file: Source filename for metadata.

    Returns:
        List of chunked Document objects with metadata.
    """
    logger.info(
        f"Chunking {len(documents)} document(s) with chunk_size={config.CHUNK_SIZE}, "
        f"overlap={config.CHUNK_OVERLAP}"
    )

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
        length_function=len,
    )

    all_chunks = []
    chunk_id = 0

    for doc in documents:
        chunks = text_splitter.split_documents([doc])
        for chunk in chunks:
            chunk_id += 1
            # Merge metadata
            chunk.metadata.update({
                "chunk_id": f"chunk_{chunk_id:04d}",
                "source_file": source_file,
                "section": _extract_section(chunk.page_content),
            })
            all_chunks.append(chunk)

    logger.info(f"Created {len(all_chunks)} chunks")
    return all_chunks


def _extract_section(text: str) -> str:
    """
    Extract the section heading from the beginning of chunk text.

    Looks for common heading patterns:
    - '#' markdown headings
    - 'SECTION:' prefix
    - Common section names (About, Departments, Admissions, etc.)
    - All-caps lines that look like headings
    - Lines at the start of the chunk before substantial text

    Args:
        text: Chunk text content.

    Returns:
        Extracted section name or 'Unknown' if no heading found.
    """
    known_sections = [
        "ABOUT", "DEPARTMENTS", "ADMISSIONS", "FEE STRUCTURE",
        "PLACEMENTS", "CAMPUS", "FACILITIES", "FACULTY", "CONTACT",
        "OVERVIEW", "INTRODUCTION", "VISION", "MISSION",
    ]

    lines = text.strip().split("\n")
    for line in lines[:5]:
        clean = line.strip()
        if not clean:
            continue

        # Check for '#' markdown headings
        if clean.startswith("#"):
            return clean.lstrip("#").strip().title()

        # Check for known section names
        upper = clean.upper()
        for section in known_sections:
            if section in upper:
                # Extract around the section name
                idx = upper.index(section)
                return clean[idx:idx + len(section)].strip()

        # Check for all-caps lines (likely headings)
        if len(clean) > 3 and len(clean) < 80 and clean.isupper():
            return clean.strip()

    # Try first non-empty line as section hint
    for line in lines[:3]:
        clean = line.strip()
        if clean and len(clean) < 100:
            return clean[:60].strip()

    return "Unknown"
