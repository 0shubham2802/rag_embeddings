raw_pages = crawl_website("https://example.com")
cleaned = [clean_text(p) for p in raw_pages]

text_chunks = []
for page in cleaned:
    text_chunks.extend(chunk_text(page))

embeddings = embed_texts(text_chunks)
vector_index = create_vector_store(embeddings)

