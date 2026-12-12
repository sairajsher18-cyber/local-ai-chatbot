from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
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


@app.post("/chat/stream")
def chat_stream(request: ChatRequest):
    def generate():
        stream = ollama.chat(model=MODEL, messages=request.messages, stream=True)
        for chunk in stream:
            yield chunk["message"]["content"]

    return StreamingResponse(generate(), media_type="text/plain")


app.mount("/app", StaticFiles(directory="static", html=True), name="static")