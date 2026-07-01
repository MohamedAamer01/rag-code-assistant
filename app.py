import streamlit as st
from rag_pipeline import generate_code

# ==========================
# PAGE CONFIG
# ==========================

st.set_page_config(
    page_title="RAG Code Assistant",
    page_icon="🤖",
    layout="wide"
)

# ==========================
# HEADER
# ==========================

st.title("🤖 RAG Code Assistant")
st.markdown(
    """
    Generate Python and Java code using:
    - FAISS Vector Database
    - RAG Architecture
    - Gemini API
    """
)

# ==========================
# SESSION STATE
# ==========================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================
# DISPLAY CHAT HISTORY
# ==========================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================
# USER INPUT
# ==========================

prompt = st.chat_input(
    "Ask a programming question..."
)

if prompt:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base and generating code..."):

            try:

                response = generate_code(prompt)

                st.markdown(response)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response
                    }
                )

            except Exception as e:

                error_message = f"❌ Error: {str(e)}"

                st.error(error_message)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message
                    }
                )

# ==========================
# SIDEBAR
# ==========================

with st.sidebar:

    st.header("⚙️ Information")

    st.markdown("""
    **Model:**
    - Gemini 2.5 Flash

    **Vector Database:**
    - FAISS

    **Embeddings:**
    - BAAI/bge-base-en-v1.5

    **Languages:**
    - Python
    - Java
    """)

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()