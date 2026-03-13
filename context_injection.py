def build_prompt(query, retrieved_chunks):
    # Extracts the first element of each sub-list
    context = "\n".join([chunk[0] for chunk in retrieved_chunks])
    
    prompt = f"""
Use the context below to answer the question.

Context:
{context}

Question: 
{query}

Answer:
"""
    return prompt