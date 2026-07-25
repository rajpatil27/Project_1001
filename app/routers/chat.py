from fastapi import APIRouter, HTTPException
import requests

from app.services.chat_service import generate_customer_care_reply
from app.models.schemas import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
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
            detail="The AI model took too long to respond."
        )

    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Ollama request failed: {error}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {error}"
        )