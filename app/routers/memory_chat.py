import requests

from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    MemoryChatRequest,
    MemoryChatResponse,
)
from app.services.chat_service import (
    generate_customer_care_reply,
)
from app.services.memory_service import (
    add_message,
    clear_conversation,
    get_conversation,
)


router = APIRouter()


@router.post(
    "/memory-chat",
    response_model=MemoryChatResponse,
)
def memory_chat(request: MemoryChatRequest):
    try:
        history = get_conversation(request.session_id)

        reply = generate_customer_care_reply(
            message=request.message,
            conversation_history=history,
        )

        add_message(
            session_id=request.session_id,
            role="user",
            content=request.message,
        )

        add_message(
            session_id=request.session_id,
            role="assistant",
            content=reply,
        )

        return MemoryChatResponse(
            success=True,
            session_id=request.session_id,
            reply=reply,
        )

    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama.",
        )

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="The AI model took too long to respond.",
        )

    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Ollama request failed: {error}",
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {error}",
        )


@router.get("/memory-chat/{session_id}")
def get_memory(session_id: str):
    return {
        "session_id": session_id,
        "messages": get_conversation(session_id),
    }


@router.delete("/memory-chat/{session_id}")
def delete_memory(session_id: str):
    deleted = clear_conversation(session_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Conversation session not found.",
        )

    return {
        "success": True,
        "message": "Conversation memory cleared.",
    }