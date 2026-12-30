
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from chatbot import QwenChatbot

app = FastAPI(
    title="Qwen3 8B API",
    description="Local AI model inference API",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "model": "qwen3:8b-q4_K_M",
        "status": "API running"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        chatbot = QwenChatbot()
        answer = chatbot.chat(request.message)

        return {
            "model": "qwen3:8b-q4_K_M",
            "response": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail="Model inference failed"
        ) from error
