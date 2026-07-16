# IMPLEMENTATION_PLAN.md

# BVRITH College FAQ Chatbot

## Implementation Plan

Version: 1.0

---

# Purpose

This document provides the recommended implementation sequence for developing the BVRITH College FAQ Chatbot.

Each phase should be completed, tested, and verified before moving to the next phase.

Avoid implementing everything at once.

---

# Development Strategy

Follow an incremental development approach.

Each completed phase should leave the application in a working state.

At every stage:

- Write clean code.
- Test thoroughly.
- Commit to Git.
- Verify functionality before proceeding.

---

# Phase 1 — Project Setup

## Objectives

Create the project foundation.

### Tasks

- Create project directory structure.
- Initialize Git repository.
- Create Python virtual environment.
- Install dependencies.
- Configure `.env`.
- Create `requirements.txt`.
- Create `README.md`.
- Add project documentation.

### Deliverables

- Working project structure
- Virtual environment
- Git repository
- Dependencies installed

---

# Phase 2 — Configuration & Logging

## Objectives

Centralize configuration.

### Tasks

Create

- config.py
- logger.py

Configuration should include

- API Keys
- Model names
- Chunk size
- Chunk overlap
- Top-K
- Vector DB location
- Knowledge Base location
- Temperature
- Maximum tokens

Configure application logging.

### Deliverables

- Config module
- Logging module

---

# Phase 3 — Website Scraper

## Objectives

Build the knowledge base generator.

### Tasks

- Crawl the official BVRITH website.
- Extract factual content.
- Remove duplicate content.
- Ignore menus.
- Ignore advertisements.
- Ignore banners.
- Preserve useful tables.
- Preserve headings.

Output

Structured website data.

### Deliverables

Working scraper.

---

# Phase 4 — Knowledge Base Generation

## Objectives

Generate the DOCX knowledge base.

### Tasks

Generate

knowledge_base/bvrith.docx

Organize content into

- About
- Departments
- Admissions
- Fee Structure
- Placements
- Campus & Facilities
- Faculty
- Contact

### Deliverables

Structured DOCX knowledge base.

---

# Phase 5 — Document Loading

## Objectives

Load the knowledge base.

### Tasks

Use

Docx2txtLoader

Load

knowledge_base/bvrith.docx

Verify

- document loads
- headings preserved
- metadata available

### Deliverables

Working document loader.

---

# Phase 6 — Text Preprocessing

## Objectives

Prepare the document for chunking.

### Tasks

- Remove duplicates.
- Remove empty paragraphs.
- Normalize whitespace.
- Preserve headings.
- Preserve tables where possible.

### Deliverables

Clean document.

---

# Phase 7 — Document Chunking

## Objectives

Split the document into semantic chunks.

### Tasks

Use

RecursiveCharacterTextSplitter

Default

Chunk Size

1000

Chunk Overlap

200

Attach metadata

- source filename
- section
- page
- chunk ID

### Deliverables

Chunk list.

---

# Phase 8 — Embedding Generation

## Objectives

Generate embeddings.

### Tasks

Embedding Model

text-embedding-3-small

Generate embeddings.

Store metadata.

Avoid duplicate embedding generation.

### Deliverables

Embedding vectors.

---

# Phase 9 — Persistent Vector Database

## Objectives

Create ChromaDB.

### Tasks

Store

- embeddings
- chunks
- metadata

Persist to disk.

On startup

Load existing DB if available.

Otherwise

Create a new one.

### Deliverables

Persistent ChromaDB.

---

# Phase 10 — Semantic Retrieval

## Objectives

Build retriever.

### Tasks

Receive user query.

Convert to embedding.

Retrieve

Top-K

Relevant chunks.

Return

- chunk text
- metadata
- similarity scores

### Deliverables

Working retriever.

---

# Phase 11 — Prompt Construction

## Objectives

Build grounded prompt.

### Tasks

Combine

Ground Prompt

Conversation History

Retrieved Context

User Question

Generate final prompt.

### Deliverables

Prompt builder.

---

# Phase 12 — LLM Integration

## Objectives

Generate responses.

### Tasks

Use GPT-4o Mini.

Generate grounded responses.

Support

- citations
- refusals
- conflict handling

### Deliverables

Working response generator.

---

# Phase 13 — Greeting Handler

## Objectives

Handle greetings separately.

### Tasks

Recognize

- Hi
- Hello
- Hey
- Good Morning
- Good Afternoon
- Good Evening

Respond professionally.

Bypass retrieval.

Bypass citations.

### Deliverables

Greeting handler.

---

# Phase 14 — Conversation Memory

## Objectives

Support follow-up questions.

### Tasks

Maintain

Session conversation history.

Allow

Context-aware follow-up questions.

### Deliverables

Conversation memory.

---

# Phase 15 — Streamlit Interface

## Objectives

Build the frontend.

### Sidebar

Display

- Knowledge Base status
- Loaded document
- Chunk count
- Embedding model
- Chunk size
- Chunk overlap
- Top-K
- Vector DB status
- Latency
- Refresh button
- Optional section filter

### Main Area

Display

- Chat history
- User messages
- Assistant responses
- Citations

### Deliverables

Working Streamlit UI.

---

# Phase 16 — Knowledge Base Refresh

## Objectives

Implement refresh functionality.

### Tasks

When user clicks

Refresh Knowledge Base

Perform

- Website scraping
- DOCX regeneration
- Delete existing vector DB
- Chunking
- Embedding generation
- ChromaDB recreation
- Retriever reload

### Deliverables

Working refresh system.

---

# Phase 17 — Error Handling

## Objectives

Improve reliability.

### Handle

- Missing DOCX
- Missing DB
- API failures
- Internet failures
- Empty retrieval
- Invalid user input
- Unexpected exceptions

Display meaningful error messages.

### Deliverables

Robust application.

---

# Phase 18 — Logging

## Objectives

Track application behavior.

Log

- Startup
- Shutdown
- Website scraping
- DOCX generation
- Refresh
- Chunking
- Embeddings
- Retrieval
- Responses
- Errors

### Deliverables

Comprehensive logging.

---

# Phase 19 — Evaluation Framework

## Objectives

Implement chatbot evaluation.

Support

1. Functional
2. Quality
3. Safety
4. Security
5. Robustness
6. Performance
7. Context
8. RAGAS

Generate evaluation report.

### Deliverables

Evaluation system.

---

# Phase 20 — Testing

## Objectives

Test every module.

### Unit Tests

- Website scraper
- Knowledge base generator
- Document loader
- Chunker
- Embedding module
- Vector DB
- Retriever
- Prompt builder
- Generator
- Greeting handler

### Integration Tests

Verify complete RAG pipeline.

### Deliverables

Passing test suite.

---

# Phase 21 — Performance Optimization

## Objectives

Improve efficiency.

### Optimize

- Startup time
- Retrieval latency
- Embedding generation
- API usage
- Memory usage
- Duplicate operations

Reuse persistent ChromaDB whenever possible.

### Deliverables

Optimized application.

---

# Phase 22 — Final Verification

## Verify

✓ Website scraping works.

✓ Knowledge base generated.

✓ DOCX created.

✓ ChromaDB persists.

✓ Retrieval returns relevant chunks.

✓ Responses are grounded.

✓ Citations displayed.

✓ Greetings handled correctly.

✓ Refusal policy works.

✓ Conversation history works.

✓ Refresh Knowledge Base works.

✓ Logging works.

✓ Error handling works.

✓ Streamlit UI works.

✓ Evaluation report generated.

✓ RAGAS metrics available.

---

# Git Workflow

Commit after every completed phase.

Example

```
Phase 1 - Initial project setup

Phase 2 - Configuration module completed

Phase 3 - Website scraper implemented

Phase 4 - Knowledge base generation completed

Phase 5 - Document loader implemented

...

Phase 22 - Final verification completed
```

Use meaningful commit messages.

---

# Recommended Development Order

```
Project Setup
      │
      ▼
Configuration
      │
      ▼
Website Scraper
      │
      ▼
Knowledge Base Generator
      │
      ▼
Document Loader
      │
      ▼
Preprocessing
      │
      ▼
Chunking
      │
      ▼
Embeddings
      │
      ▼
ChromaDB
      │
      ▼
Retriever
      │
      ▼
Prompt Builder
      │
      ▼
LLM Integration
      │
      ▼
Greeting Handler
      │
      ▼
Conversation Memory
      │
      ▼
Streamlit UI
      │
      ▼
Knowledge Base Refresh
      │
      ▼
Logging
      │
      ▼
Evaluation
      │
      ▼
Testing
      │
      ▼
Performance Optimization
      │
      ▼
Final Verification
```

---

# Definition of Done

The project is considered complete when:

- The application can generate a knowledge base from the official BVRITH website.
- The knowledge base is stored as a structured DOCX document.
- The document is chunked and embedded.
- A persistent ChromaDB vector database is created and reused across restarts.
- Users can ask questions through the Streamlit interface.
- Every factual answer is generated only from retrieved context.
- Every factual answer includes visible citations.
- Greetings receive a professional response without retrieval.
- Unknown or unsupported questions are politely refused.
- Conversation history is maintained during the session.
- The knowledge base can be refreshed manually.
- The chatbot successfully passes the required evaluation tests and generates an evaluation report.