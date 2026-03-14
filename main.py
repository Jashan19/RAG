import streamlit as st

from pdfload import extract_text
from chunking import create_chunks
from llm import llm
from embeddings import embed_chunks
from query import create_query
from store_vector_dB import store_vectors
from similarity_search import similarity_search
from context_injection import build_prompt
st.title("📄 PDF RAG Project")
uploaded_file = st.file_uploader("Upload PDF", type="pdf")
if uploaded_file is not None and "collection" not in st.session_state:
    with open("uploaded.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success("PDF uploaded successfully")

    text = extract_text("uploaded.pdf")
    chunks = create_chunks(text)
    embeddings = embed_chunks(chunks)
    collection = store_vectors(chunks, embeddings)
    st.session_state.collection = collection
    st.write("PDF processed and stored in Vector DB")
query = st.chat_input("Ask something about the PDF")

if query and "collection" in st.session_state:

    st.chat_message("user").write(query)
    query_embedding = create_query(query)
    results = similarity_search(
        st.session_state.collection,
        query_embedding
    )

    prompt = build_prompt(query, results)

    response = llm.invoke(prompt)

    st.chat_message("assistant").write(response)