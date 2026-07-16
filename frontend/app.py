"""
Streamlit Frontend for BVRITH College FAQ Chatbot.

Provides a professional chat interface with sidebar for status information
and knowledge base management.
"""

import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from backend.pipeline import RAGPipeline
from backend.config import config
from backend.logger import logger

APP_VERSION = "20260704-01"

# Page configuration
st.set_page_config(
    page_title="BVRITH College Information Assistant",
    page_icon="🎓",
    layout="wide",
)

# Custom CSS for professional look
st.markdown("""
<style>
    .main-header {
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .citation {
        font-size: 0.85rem;
        color: #555;
        border-left: 3px solid #4CAF50;
        padding-left: 10px;
        margin: 5px 0;
    }
    .error-msg {
        color: #d32f2f;
        font-size: 0.9rem;
    }
    .sidebar-status {
        margin-bottom: 1rem;
    }
    .sidebar-label {
        font-weight: 600;
        font-size: 0.85rem;
    }
    .sidebar-value {
        font-size: 0.85rem;
        color: #333;
    }
    stChatMessage {
        background-color: #f9f9f9;
    }
</style>
""", unsafe_allow_html=True)


# Initialize pipeline
def init_pipeline():
    """Initialize the RAG pipeline."""
    logger.info("Initializing pipeline from Streamlit frontend")
    return RAGPipeline()


def main():
    """Main Streamlit application."""

    # Initialize pipeline
    pipeline = init_pipeline()

    # Direct filesystem diagnostics
    direct_kb_exists = os.path.exists(config.knowledge_base_path)
    direct_db_exists = os.path.exists(config.vector_db_path) and bool(os.listdir(config.vector_db_path))

    # Title
    st.markdown('<div class="main-header">🎓 BVRITH College Information Assistant</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-header">Ask questions about BVRITH College — answers are '
        'grounded in the official knowledge base.</div>',
        unsafe_allow_html=True,
    )
    st.caption(f"App version: {APP_VERSION}")

    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # --- Sidebar ---
    with st.sidebar:
        st.markdown("## 📊 System Status")

        # Get pipeline status
        status = pipeline.get_status()

        with st.container():
            st.markdown("### Knowledge Base")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Status**")
                kb_status = "✅ Loaded" if direct_kb_exists else "❌ Not Found"
                st.markdown(f"{kb_status}")
            with col2:
                st.markdown("**Document**")
                st.markdown(f"`bvrith.docx`")

            st.markdown("**KB Path**")
            st.code(config.knowledge_base_path, language="text")

            st.markdown("**Chunk Count**")
            st.markdown(f"{status.get('chunk_count', 'N/A')}")

        st.divider()

        with st.container():
            st.markdown("### Vector Database")
            db_status = "✅ Connected" if direct_db_exists else "⏳ Not Built"
            st.markdown(f"**Status:** {db_status}")
            st.markdown("**DB Path**")
            st.code(config.vector_db_path, language="text")

            if status.get("chunk_count"):
                st.markdown(f"**Model:** `{status.get('embedding_model', 'N/A')}`")

        st.divider()

        with st.container():
            st.markdown("### Configuration")
            st.markdown(f"**Chunk Size:** {status.get('chunk_size', config.CHUNK_SIZE)}")
            st.markdown(f"**Chunk Overlap:** {status.get('chunk_overlap', config.CHUNK_OVERLAP)}")
            st.markdown(f"**Top-K:** {status.get('top_k', config.TOP_K)}")
            st.markdown(f"**LLM Model:** `{status.get('llm_model', config.LLM_MODEL)}`")
            st.markdown("**Current Working Directory**")
            st.code(status.get('cwd', 'N/A'), language='text')
            st.markdown("**Configured Project Root**")
            st.code(status.get('root_dir', 'N/A'), language='text')

        st.divider()

        # Session info
        with st.container():
            st.markdown("### Session")
            st.markdown(f"**Messages:** {len(st.session_state.messages)}")

            if status.get("pipeline_error"):
                st.markdown("**Last Error**")
                st.markdown(f"`{status.get('pipeline_error')}`")

            # Response latency tracking
            if "last_latency" in st.session_state:
                last = st.session_state.last_latency
                st.markdown(f"**Last Response:** {last:.2f}s")

        st.divider()

        # Refresh Knowledge Base Button
        st.markdown("### Maintenance")
        if st.button("🔄 Refresh Knowledge Base", use_container_width=True):
            with st.spinner("Refreshing knowledge base..."):
                success = pipeline.refresh()
                if success:
                    st.success("Knowledge base refreshed successfully!")
                    st.rerun()
                else:
                    st.error("Failed to refresh knowledge base.")

    # --- Main Chat Area ---
    chat_container = st.container()

    # Display chat messages
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

                # Display citations for assistant messages
                if message["role"] == "assistant" and message.get("citations"):
                    with st.expander("📚 Sources", expanded=False):
                        for citation in set(message["citations"]):
                            st.markdown(f'<div class="citation">{citation}</div>',
                                        unsafe_allow_html=True)

    # Chat input
    if prompt := st.chat_input("Ask a question about BVRITH College..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Searching knowledge base..."):
                # Get answer
                chat_history = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages[:-1]  # Exclude current question
                ]
                result = pipeline.answer_question(prompt, chat_history)

            response = result.get("response", "I'm sorry, I couldn't process your request.")
            citations = result.get("citations", [])
            latency = result.get("latency", 0)
            error = result.get("error")

            # Store latency
            st.session_state.last_latency = latency

            # Display response
            st.markdown(response)

            # Show citations
            if citations:
                with st.expander("📚 Sources", expanded=True):
                    for citation in set(citations):
                        st.markdown(f'<div class="citation">{citation}</div>',
                                    unsafe_allow_html=True)

            # Show error if any
            if error:
                st.markdown(f'<div class="error-msg">⚠️ {error}</div>',
                            unsafe_allow_html=True)

            # Show latency
            st.caption(f"Response time: {latency:.2f}s")

        # Add assistant response to history
        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "citations": citations,
        })


if __name__ == "__main__":
    main()