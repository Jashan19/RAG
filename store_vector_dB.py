# import faiss
# import numpy as np
# def store_vectors(embeddings):
#     dim=len(embeddings[0])
#     index=faiss.IndexFlatL2(dim)
#     vectors = np.array(embeddings).astype("float32")
#     index.add(vectors)
#     return index
import chromadb
def store_vectors(chunks, embeddings):
    client=chromadb.Client()
    collection=client.create_collection(name="pdf_rag")
    for i, chunk in enumerate(chunks):
        collection.add(
            documents=[chunk],
            embeddings=[embeddings[i]],
            ids=[str(i)]
        )
    return collection