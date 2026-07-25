from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import uuid
import os

from app.services.stt_service import speech_to_text

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/speech-to-text")
async def speech_to_text_endpoint(audio: UploadFile = File(...)):

    allowed_extensions = [".wav", ".mp3", ".m4a", ".flac", ".ogg"]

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

        return {
            "success": True,
            "text": transcription,
            "language": language,
            "language_probability": probability
        }

    finally:

        if os.path.exists(temporary_path):
            os.remove(temporary_path)