"""
Simple Streamlit UI for the local RAG chatbot.

Run:
    streamlit run app.py

Classroom tip (for instructors — not shown in the UI):
    After exploring a few answers and retrieved chunks, run:
        python evaluate.py
    to evaluate this RAG system with RAGAS metrics.
"""

import streamlit as st

from rag import RETRIEVE_K, ask, build_vector_store


# Configure the Streamlit page.
st.set_page_config(page_title="Local RAG Chatbot", page_icon="📘", layout="centered")

st.title("Local RAG Chatbot")
st.caption("NovaTech Solutions handbook — a simple teaching demo for RAG + RAGAS")


# Build or load the vector store.
# cache_resource prevents Streamlit from repeating this work on every interaction
# during the same session.
@st.cache_resource
def load_knowledge_base():
    build_vector_store()
    return True


with st.spinner("Loading knowledge base..."):
    try:
        load_knowledge_base()
    except Exception as exc:
        st.error(f"Could not load the knowledge base: {exc}")
        st.stop()


# Sidebar contains controls that affect how we interact with the RAG system.
with st.sidebar:
    st.header("Settings")

    # Show or hide the chunks retrieved by the retriever.
    show_context = st.checkbox("Show retrieved context", value=True)

    # k controls how many document chunks the retriever returns.
    # This is useful for demonstrating how retrieval settings can affect RAG.
    k = st.slider("Retriever k (number of chunks)", min_value=1, max_value=5, value=RETRIEVE_K)

    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()


# Streamlit reruns the script whenever the user interacts with the app.
# session_state lets us keep the conversation history across those reruns.
if "messages" not in st.session_state:
    st.session_state.messages = []


st.write(
    "Ask a question about NovaTech policies "
    "(leave, benefits, remote work, security, travel, code of conduct)."
)


# Display previous messages so the application behaves like a chat interface.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        # For assistant messages, optionally display the chunks
        # that were retrieved from the vector store.
        if message["role"] == "assistant" and show_context and message.get("contexts"):
            st.markdown("**Retrieved Context**")

            for i, context in enumerate(message["contexts"], start=1):
                source = message.get("sources", ["unknown"] * len(message["contexts"]))[i - 1]

                with st.expander(f"Chunk {i} — {source}", expanded=False):
                    st.write(context)


# chat_input gives us the user's question at the bottom of the page.
question = st.chat_input("Ask a question about NovaTech policies...")

if question and question.strip():
    user_text = question.strip()

    # Add the user's question to the conversation history.
    st.session_state.messages.append({"role": "user", "content": user_text})

    with st.chat_message("user"):
        st.write(user_text)

    with st.chat_message("assistant"):
        with st.spinner("Retrieving context and generating answer..."):
            try:
                # ask() runs the actual RAG pipeline:
                # question → retrieval → context → LLM → answer
                result = ask(user_text, k=k)
            except Exception as exc:
                st.error(f"RAG error: {exc}")
                st.stop()

        answer = result["answer"]

        # Extract the source filename from each retrieved document.
        # This helps the learner see where the retrieved context came from.
        sources = [doc.metadata.get("source", "unknown") for doc in result["source_documents"]]

        st.write(answer)

        # Display the retrieved chunks when the sidebar option is enabled.
        if show_context:
            if not result["contexts"]:
                st.info("No context was retrieved.")
            else:
                st.markdown("**Retrieved Context**")

                for i, context in enumerate(result["contexts"], start=1):
                    with st.expander(f"Chunk {i} — {sources[i - 1]}", expanded=(i == 1)):
                        st.write(context)

        # Save the assistant's answer and retrieved context so they
        # can be displayed again when Streamlit reruns the script.
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
                "contexts": result["contexts"],
                "sources": sources,
            }
        )