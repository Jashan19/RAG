from pdfload import extract_text
from chunking import create_chunks
from llm import llm
from embeddings import embed_chunks
from query import create_query
from store_vector_dB import store_vectors
from similarity_search import similarity_search
from context_injection import build_prompt
# 1️⃣ Extract text from PDF
text = extract_text("uploaded.pdf")
# 2️⃣ Create chunks
chunks = create_chunks(text)
# 3️⃣ Create embeddings
embeddings = embed_chunks(chunks)
# 4️⃣ Store in vector DB
collection = store_vectors(chunks, embeddings)
# 5️⃣ User query
query = input("Ask a question: ")
# 6️⃣ Query embedding
query_embedding = create_query(query)
# 7️⃣ Similarity search
results = similarity_search(collection, query_embedding)
# 8️⃣ Context injection
while(True):
    prompt = build_prompt(query, results)
    res=llm.invoke(prompt)
    print("\nPrompt sent to LLM:\n")
    print(res)