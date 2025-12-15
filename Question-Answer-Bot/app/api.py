from fastapi import FastAPI
app = FastAPI()

@app.post("/ask")
def ask(question: str):
    context = retrieve_context(question, vector_index, text_chunks)
    answer = answer_question(question, context)
    return {"answer": answer}
