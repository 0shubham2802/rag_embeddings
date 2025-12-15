def retrieve_context(question, index, chunks, k=3):
    q_embedding = embed_texts([question])[0]
    distances, indices = index.search(
        np.array([q_embedding]).astype("float32"), k
    )
    return "\n".join([chunks[i] for i in indices[0]])
