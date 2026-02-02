from fastapi import FastAPI
from app.rag import rag_answer

app = FastAPI()


@app.get("/ask")
def ask(question: str):
    return {"answer": rag_answer(question)}
