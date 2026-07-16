# ARCHITECTURE.md

# BVRITH College FAQ Chatbot - System Architecture

Version: 1.0

---

# 1. Overview

The BVRITH College FAQ Chatbot is a Retrieval-Augmented Generation (RAG) application designed to answer user queries using only information retrieved from a locally maintained knowledge base generated from the official BVRITH website.

The system is composed of independent modules responsible for:

- Knowledge Base Generation
- Knowledge Base Management
- Document Processing
- Embedding Generation
- Vector Database Management
- Semantic Retrieval
- LLM Response Generation
- Streamlit User Interface
- Evaluation Framework

Each module should be loosely coupled and independently maintainable.

---

# 2. High-Level Architecture

```
                         Official BVRITH Website
                                   │
                                   ▼
                         Website Scraper Module
                                   │
                                   ▼
                    Knowledge Base Generator (.docx)
                                   │
                                   ▼
                    knowledge_base/bvrith.docx
                                   │
                                   ▼
                         Document Loader Module
                                   │
                                   ▼
                        Text Preprocessing Module
                                   │
                                   ▼
                     RecursiveCharacterTextSplitter
                                   │
                                   ▼
                          Document Chunk Objects
                                   │
                                   ▼
                        Embedding Generation Module
                                   │
                                   ▼
                  text-embedding-3-small Embeddings
                                   │
                                   ▼
                       Persistent ChromaDB Vector Store
                                   │
                                   ▼
                          Semantic Retriever (Top-K)
                                   │
                                   ▼
                      Retrieved Context + Metadata
                                   │
                                   ▼
                         Ground Prompt Construction
                                   │
                                   ▼
                         GPT-4o Mini (OpenRouter)
                                   │
                                   ▼
                     Final Response with Citations
                                   │
                                   ▼
                          Streamlit Chat Interface
```

---

# 3. System Components

## 3.1 Website Scraper

Responsibilities

- Crawl the official BVRITH website.
- Extract only factual information.
- Ignore navigation menus.
- Ignore advertisements.
- Ignore duplicated content.
- Ignore unnecessary images.
- Preserve useful tables whenever possible.

Input

Official website URL

Output

Raw structured website content.

---

## 3.2 Knowledge Base Generator

Responsibilities

- Organize scraped content.
- Create structured sections.
- Generate a DOCX document.
- Save inside

knowledge_base/bvrith.docx

This document becomes the single source of truth.

---

## 3.3 Document Loader

Responsibilities

- Load the DOCX.
- Read all text.
- Preserve metadata.
- Pass data to preprocessing.

Recommended Loader

Docx2txtLoader

---

## 3.4 Text Preprocessing

Responsibilities

- Remove duplicate paragraphs.
- Remove empty lines.
- Normalize whitespace.
- Preserve headings.
- Preserve logical structure.

Output

Clean document ready for chunking.

---

## 3.5 Chunking Module

Responsibilities

Split documents into semantically meaningful chunks.

Recommended Splitter

RecursiveCharacterTextSplitter

Configuration

Chunk Size

1000

Chunk Overlap

200

Every chunk should preserve:

- Section
- Chunk ID
- Source filename
- Page number (if available)

---

## 3.6 Embedding Module

Responsibilities

Generate embeddings for every chunk.

Embedding Model

text-embedding-3-small

Rules

- Same model for indexing and retrieval.
- Generate embeddings only when necessary.

---

## 3.7 Vector Database

Technology

ChromaDB

Responsibilities

Store

- Chunk text
- Embeddings
- Metadata

Provide

- Semantic similarity search
- Top-K retrieval
- Metadata filtering
- Persistent storage

---

## 3.8 Retriever

Responsibilities

Receive user query.

Generate query embedding.

Search ChromaDB.

Retrieve Top-K relevant chunks.

Return

- Chunk text
- Metadata
- Similarity scores

Default

Top-K = 5

---

## 3.9 Prompt Builder

Responsibilities

Combine

Ground Prompt

+

Retrieved Context

+

Conversation History

+

User Question

Produce the final prompt sent to the LLM.

---

## 3.10 Response Generator

Responsibilities

Generate grounded responses.

Requirements

- Use only retrieved context.
- Never hallucinate.
- Include citations.
- Refuse unavailable information.

Model

GPT-4o Mini

---

## 3.11 Streamlit Frontend

Responsibilities

Provide

- Chat interface
- Sidebar
- Metrics
- Refresh button
- Conversation history

---

## 3.12 Evaluation Module

Responsibilities

Run

- RAGAS
- Functional tests
- Quality tests
- Safety tests
- Security tests
- Context tests
- Performance tests
- Robustness tests

Generate evaluation report.

---

# 4. Metadata Schema

Each chunk should contain

```
{
    chunk_id,
    source_file,
    section,
    page,
    text
}
```

---

# 5. Startup Workflow

```
Application Starts
        │
        ▼
Does knowledge_base/bvrith.docx exist?
        │
   ┌────┴────┐
   │         │
 No         Yes
   │         │
   ▼         ▼
Scrape     Load DOCX
Website
   │
   ▼
Generate DOCX
   │
   ▼
Continue
        │
        ▼
Does ChromaDB exist?
        │
   ┌────┴────┐
   │         │
 No         Yes
   │         │
   ▼         ▼
Chunk      Load ChromaDB
Document
   │
   ▼
Generate Embeddings
   │
   ▼
Create ChromaDB
        │
        ▼
Launch Streamlit
```

---

# 6. Refresh Workflow

When the user clicks

Refresh Knowledge Base

```
Refresh Button
        │
        ▼
Scrape Website
        │
        ▼
Generate New DOCX
        │
        ▼
Delete Existing ChromaDB
        │
        ▼
Chunk Document
        │
        ▼
Generate Embeddings
        │
        ▼
Create New ChromaDB
        │
        ▼
Reload Retriever
        │
        ▼
Display Success Message
```

The refresh process should never execute automatically.

---

# 7. Chat Workflow

```
User Message
      │
      ▼
Greeting?
      │
 ┌────┴────┐
 │         │
Yes       No
 │         │
 ▼         ▼
Greeting  Retrieve
Reply      Chunks
             │
             ▼
      Build Prompt
             │
             ▼
      Generate Answer
             │
             ▼
      Display Citations
```

Greeting messages bypass retrieval.

---

# 8. Folder Structure

```
project/

│
├── backend/
│   ├── scraper.py
│   ├── knowledge_base.py
│   ├── document_loader.py
│   ├── preprocessing.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── prompt_builder.py
│   ├── generator.py
│   ├── config.py
│   └── logger.py
│
├── frontend/
│   └── app.py
│
├── knowledge_base/
│   └── bvrith.docx
│
├── vector_db/
│
├── evaluation/
│   ├── ragas.py
│   ├── test_generator.py
│   ├── llm_judge.py
│   └── reports/
│
├── logs/
│
├── tests/
│
├── README.md
│
├── SPEC.md
├── ARCHITECTURE.md
├── GROUND_PROMPT.md
├── DEVELOPER_GUIDELINES.md
└── IMPLEMENTATION_PLAN.md
```

---

# 9. Module Responsibilities

| Module | Responsibility |
|---------|----------------|
| scraper.py | Scrape official BVRITH website |
| knowledge_base.py | Generate DOCX knowledge base |
| document_loader.py | Load DOCX |
| preprocessing.py | Clean extracted text |
| chunker.py | Create document chunks |
| embeddings.py | Generate embeddings |
| vector_store.py | Manage ChromaDB |
| retriever.py | Retrieve relevant chunks |
| prompt_builder.py | Build grounded prompt |
| generator.py | Generate chatbot responses |
| app.py | Streamlit application |
| ragas.py | Evaluation metrics |
| llm_judge.py | LLM-based evaluation |
| test_generator.py | Generate evaluation test cases |

---

# 10. Design Principles

The system should be:

- Modular
- Scalable
- Maintainable
- Extensible
- Fault tolerant
- Configurable

Business logic must remain independent of the Streamlit UI.

Each module should have a single responsibility.

Configuration values should never be hardcoded.

All external services should be configurable.

---

# 11. Future Enhancements

The architecture should support future additions such as:

- Multiple college knowledge bases
- PDF knowledge sources
- DOCX + PDF hybrid retrieval
- Image extraction
- OCR support
- Multi-language support
- Voice input
- Voice output
- User authentication
- Admin dashboard
- Analytics dashboard
- Scheduled knowledge base refresh
- Incremental indexing
- Hybrid search (semantic + keyword)
- Reranking models
- Citation highlighting
- Multi-agent architecture
- Cloud deployment

The architecture should be designed to accommodate these features with minimal changes.