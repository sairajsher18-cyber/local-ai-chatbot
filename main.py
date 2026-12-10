from fastapi import FastAPI
from pydantic import BaseModel
import ollama

MODEL = "llama3.2:3b"

app = FastAPI()


class ChatRequest(BaseModel):
    messages: list[dict]


@app.get("/")
def home():
    return {"status": "Chatbot API is running"}


@app.post("/chat")
def chat(request: ChatRequest):
    response = ollama.chat(model=MODEL, messages=request.messages)
    return {"reply": response["message"]["content"]}