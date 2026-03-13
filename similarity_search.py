def similarity_search(collection, query_embedding):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return results["documents"]