from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import requests

app = FastAPI(
    title="Project_1001 Chat API",
    description="AI-powered Customer Care Chat API using Ollama + Gemma",
    version="2.0.0",
)


# -----------------------------
# Request Model
# -----------------------------
class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        description="Customer message"
    )


# -----------------------------
# Response Model
# -----------------------------
class ChatResponse(BaseModel):
    success: bool
    reply: str


# -----------------------------
# AI Response Function
# -----------------------------
def generate_customer_care_reply(message: str) -> str:

    prompt = f"""
You are an experienced customer support assistant.

Your job:
- Reply politely.
- Keep the answer short.
- Give practical troubleshooting steps.
- If more information is needed, ask for it.
- Never ask for passwords, OTPs, or bank PINs.
- If you cannot solve the issue, suggest contacting customer support.

Customer Message:
{message}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma2:2b",
            "prompt": prompt,
            "stream": False
        },
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    return data["response"].strip()


# -----------------------------
# Home Endpoint
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "Project_1001 AI Chat API is running"
    }


# -----------------------------
# Chat Endpoint
# -----------------------------
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        reply = generate_customer_care_reply(request.message)

        return ChatResponse(
            success=True,
            reply=reply
        )

    except requests.exceptions.ConnectionError:

        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama. Make sure Ollama is running."
        )

    except requests.exceptions.Timeout:

        raise HTTPException(
            status_code=504,
            detail="AI model took too long to respond."
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )