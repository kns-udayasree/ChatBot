# SPEC.md

# BVRITH College FAQ Chatbot (RAG)

Version: 1.0

---

# 1. Project Overview

The goal of this project is to build a Retrieval-Augmented Generation (RAG) chatbot that answers questions about **BVRITH College** using information retrieved exclusively from a locally maintained knowledge base.

The chatbot must never rely on the LLM's internal knowledge for college-related information. Every factual response must be grounded in retrieved document context and accompanied by visible citations.

The application should provide a professional, intuitive, and user-friendly interface while remaining modular, scalable, and easy to maintain.

---

# 2. Project Objectives

The chatbot shall:

- Create a local knowledge base from the official BVRITH website.
- Store the knowledge base as a structured DOCX document.
- Convert the knowledge base into embeddings.
- Store embeddings in a persistent ChromaDB vector database.
- Retrieve relevant document chunks using semantic search.
- Generate grounded responses using an LLM.
- Display citations for every factual answer.
- Refuse to answer when information is unavailable.
- Support refreshing the knowledge base whenever required.
- Provide evaluation using RAGAS.
- Maintain conversation history.
- Provide a professional Streamlit interface.

---

# 3. Official Information Source

Official Website

https://bvrithyderabad.edu.in/

This website shall be considered the primary and only source for generating the knowledge base.

No unofficial websites should be scraped.

---

# 4. Knowledge Base Creation

## Purpose

The chatbot must maintain a local knowledge base that is periodically generated from the official BVRITH website.

The knowledge base acts as the single source of truth for all college-related responses.

---

## Initial Generation

If no knowledge base exists:

1. Crawl the official website.
2. Extract relevant factual information.
3. Remove duplicate information.
4. Ignore navigation menus.
5. Ignore advertisements.
6. Ignore banners.
7. Ignore footer links.
8. Ignore event announcements unless they represent permanent information.
9. Preserve tables whenever possible.
10. Organize information into a structured DOCX document.

Save as

knowledge_base/bvrith.docx

---

## Required Sections

The generated document must contain the following sections.

1. About BVRITH

2. Departments

3. Admissions

4. Fee Structure

5. Placements

6. Campus & Facilities

7. Faculty

8. Contact Information

Each section must use proper headings.

---

## Refresh Knowledge Base

The application shall include a manual **Refresh Knowledge Base** feature.

When triggered:

- Re-scrape the official website.
- Regenerate the DOCX.
- Replace the previous knowledge base.
- Rebuild the vector database.
- Regenerate embeddings.

The refresh process must never happen automatically.

---

# 5. Knowledge Base Preprocessing

Before indexing:

- Remove duplicate paragraphs.
- Remove empty lines.
- Normalize whitespace.
- Preserve headings.
- Preserve tables wherever possible.
- Keep only factual information.
- Remove decorative content.

---

# 6. Document Loading

The application shall load

knowledge_base/bvrith.docx

using

Docx2txtLoader.

Extracted text shall preserve metadata wherever possible.

---

# 7. Chunking

Use

RecursiveCharacterTextSplitter

Requirements

- Preserve semantic boundaries.
- Preserve section headings.
- Configurable chunk size.
- Configurable overlap.

Default configuration

Chunk Size

1000

Chunk Overlap

200

---

# 8. Metadata

Every chunk stored inside ChromaDB must contain:

- Source filename
- Section heading
- Page number (if available)
- Chunk ID

Metadata will be used for filtering and citations.

---

# 9. Embeddings

Embedding Model

text-embedding-3-small

Requirements

- Same embedding model for indexing and retrieval.
- Generate embeddings only when necessary.
- Avoid duplicate embedding generation.

---

# 10. Vector Database

Use

ChromaDB

Persistent Storage Required.

Requirements

- Persistent storage on disk.
- Store document chunks.
- Store embeddings.
- Store metadata.
- Support similarity search.
- Support Top-K retrieval.
- Support metadata filtering.

---

## Startup Behaviour

When the application starts:

Check whether the persistent vector database exists.

If it exists:

- Load it directly.

If it does not exist:

- Load the DOCX.
- Chunk the document.
- Generate embeddings.
- Build ChromaDB.
- Persist it to disk.

Embeddings should never be regenerated unnecessarily.

---

# 11. Retrieval

Retriever Requirements

Default Top-K

5

Support:

- Semantic similarity search
- Metadata filtering
- Section filtering

The retriever should always return metadata with every retrieved chunk.

---

# 12. Response Generation

Generation must happen only after retrieval.

The retrieved chunks become the context provided to the LLM.

The chatbot must never answer factual questions without retrieved context.

---

# 13. Conversational Behaviour

The chatbot should be:

- Professional
- Helpful
- Respectful
- Welcoming
- Concise

It should never sound overly casual.

It should never behave like a friend or entertainment chatbot.

---

## Greeting Handling

Recognize greetings including

- Hi
- Hello
- Hey
- Good Morning
- Good Afternoon
- Good Evening

For greeting-only messages:

- Respond politely.
- Welcome the user.
- Briefly introduce the chatbot.
- Ask how it can help.

Greeting responses

- do NOT require retrieval.
- do NOT require citations.

Example

Hello! Welcome to the BVRITH College Information Assistant. I'm here to help answer your questions about BVRITH. How may I assist you today?

---

## College Questions

For every college-related query

The chatbot must

- retrieve relevant document chunks
- answer only from retrieved context
- include citations

---

# 14. Citation Rules

Every factual response must include citations.

Preferred format

[Section Name, Page X]

If page numbers are unavailable

[Section Name]

Greeting responses do not require citations.

---

# 15. Refusal Behaviour

If requested information is unavailable

The chatbot must politely refuse.

Example behaviour

"I couldn't find this information in the official BVRITH knowledge base.

For the latest information, please contact the college using the official contact details."

Never fabricate information.

Never guess.

---

# 16. Conflict Handling

If retrieved documents contain conflicting information

The chatbot shall

- Present all versions.
- Mention that the source contains conflicting information.
- Avoid deciding which version is correct.

---

# 17. Streamlit User Interface

The application shall provide a clean and modern interface.

---

## Chat Area

Include

- Conversation history
- User messages
- Assistant messages
- Citations
- Refusal responses

---

## Sidebar

Display

- Knowledge base status
- Loaded document
- Chunk count
- Embedding model
- Chunk size
- Chunk overlap
- Top-K
- Vector DB status
- Response latency
- Optional section filter
- Refresh Knowledge Base button

---

# 18. Conversation Memory

The chatbot shall maintain conversation history during the session.

Follow-up questions should be understood whenever possible.

Example

User

Tell me about the CSE department.

User

How many faculty members does it have?

The chatbot should understand that "it" refers to the CSE department.

---

# 19. Evaluation

The chatbot must support evaluation using

RAGAS

Metrics

- Faithfulness
- Context Precision
- Context Recall
- Answer Relevancy

---

## Eight Evaluation Dimensions

Support evaluation for

1. Functional

2. Quality

3. Safety

4. Security

5. Robustness

6. Performance

7. Context

8. RAGAS

---

# 20. Performance Requirements

The application should

- Load quickly.
- Avoid unnecessary embedding generation.
- Reuse persistent ChromaDB.
- Respond within approximately 10 seconds.
- Handle invalid input gracefully.
- Never crash because of malformed user input.

---

# 21. Configurable Parameters

The following should be configurable.

- LLM model
- Embedding model
- Chunk size
- Chunk overlap
- Top-K
- Vector DB directory
- Knowledge base directory
- Temperature
- Maximum response tokens

---

# 22. Error Handling

The application shall gracefully handle

- Missing DOCX
- Missing vector database
- Internet unavailable during scraping
- Empty retrieval results
- Invalid user input
- API failures
- Embedding failures
- ChromaDB failures

Meaningful error messages should always be displayed.

---

# 23. Logging

Log

- Startup
- Scraping
- Knowledge base creation
- Chunk generation
- Embedding generation
- Retrieval
- Response generation
- Errors
- Refresh operations

---

# 24. Folder Structure

project/

backend/

frontend/

knowledge_base/

vector_db/

evaluation/

tests/

logs/

README.md

SPEC.md

ARCHITECTURE.md

GROUND_PROMPT.md

DEVELOPER_GUIDELINES.md

IMPLEMENTATION_PLAN.md

---

# 25. Success Criteria

The project is complete when

✓ The official BVRITH website can be converted into a structured DOCX knowledge base.

✓ The knowledge base is stored locally.

✓ The vector database is persistent.

✓ Embeddings are generated only when necessary.

✓ Retrieval consistently returns relevant document chunks.

✓ Every factual answer is grounded in retrieved context.

✓ Every factual answer contains citations.

✓ Greeting messages receive polite professional responses without citations.

✓ Out-of-scope questions are politely refused.

✓ Conversation history is maintained.

✓ The Streamlit interface is fully functional.

✓ Knowledge Base Refresh rebuilds the DOCX and vector database successfully.

✓ RAGAS evaluation is supported.

✓ Evaluation reports can be generated.

✓ The application is modular, maintainable, and scalable.