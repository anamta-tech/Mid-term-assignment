
import streamlit as st
from pdf_processor import extract_text_from_pdf
from chunking import split_text_into_chunks
from embeddings import create_embeddings
from pinecone_db import upload_embeddings, search_similar_chunks
from gemini_ai import generate_answer

st.set_page_config(
    page_title="Smart PDF AI Assistant",
    page_icon="📚",
    layout="wide"
)

# Session State
if "pdf_processed" not in st.session_state:
    st.session_state["pdf_processed"] = False

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

# Sidebar
with st.sidebar:
    st.title("📚 Smart PDF Assistant")
    st.write("Your personal AI document reader.")
    st.divider()
    st.subheader("How to use")
    st.write("1. Upload a PDF.")
    st.write("2. Click Process PDF.")
    st.write("3. Ask questions.")
    st.write("4. Read AI answers.")

    if st.button("🗑️ Clear Chat"):
        st.session_state["chat_history"] = []

# Main page
st.title("📖 Chat with Your PDF")
st.write("Upload your document and ask anything about its content.")

pdf_file = st.file_uploader("Choose your PDF file", type="pdf")

if pdf_file is not None:
    if st.button("⚙️ Process PDF"):
        text = extract_text_from_pdf(pdf_file)
        chunks = split_text_into_chunks(text)

        with st.spinner("Creating embeddings..."):
            embeddings = create_embeddings(chunks)

        with st.spinner("Uploading to Pinecone..."):
            upload_embeddings(chunks, embeddings)

        st.session_state["pdf_processed"] = True
        st.session_state["chat_history"] = []

        st.success("PDF processed successfully!")

if st.session_state["pdf_processed"]:
    st.divider()
    st.subheader("💬 Ask Your Questions")

    question = st.text_input("Enter your question about the PDF:")

    if st.button("Get Answer") and question.strip():

        with st.spinner("AI is preparing your answer..."):
            question_embedding = create_embeddings([question])[0]

            relevant_chunks = search_similar_chunks(
                question_embedding
            )

            context = "\n".join(relevant_chunks)
            answer = generate_answer(question, context)

        st.session_state["chat_history"].append({
            "question": question,
            "answer": answer
        })

    st.divider()
    st.subheader("📝 Chat History")

    for chat in st.session_state["chat_history"]:
        st.markdown("** You:**")
        st.write(chat["question"])

        st.markdown("** AI Assistant:**")
        st.write(chat["answer"])
        st.divider()