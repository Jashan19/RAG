from sentence_transformers import SentenceTransformer
model=SentenceTransformer("all-miniLM-L6-v2")
def create_query(query):
    return model.encode(query)