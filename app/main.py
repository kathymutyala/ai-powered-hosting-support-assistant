
from fastapi import FastAPI
from app.models.chat import ChatRequest
from app.services.support import get_support_answer


app = FastAPI(
    title="AI Hosting Support Assistant",
    description="An AI-powered hosting support application",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "AI Hosting Support Assistant is running"
    }

@app.post("/chat")
def chat(request: ChatRequest):
    answer = get_support_answer(request.question)

    return {
        "question": request.question,
        "answer": answer
    }
