from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import os
import uuid

from app.services.stt_service import speech_to_text
from app.services.chat_service import generate_customer_care_reply
from app.models.schemas import VoiceChatResponse

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/voice-chat", response_model=VoiceChatResponse)
async def voice_chat(audio: UploadFile = File(...)):

    allowed_extensions = [".wav", ".mp3", ".m4a", ".ogg", ".flac"]

    extension = Path(audio.filename).suffix.lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported audio format."
        )

    temporary_path = os.path.join(
        UPLOAD_DIR,
        f"{uuid.uuid4()}{extension}"
    )

    try:

        with open(temporary_path, "wb") as buffer:
            buffer.write(await audio.read())

        transcription, language, probability = speech_to_text(
            temporary_path
        )

        reply = generate_customer_care_reply(
            transcription
        )

        return VoiceChatResponse(
            success=True,
            transcription=transcription,
            reply=reply
        )

    finally:

        if os.path.exists(temporary_path):
            os.remove(temporary_path)