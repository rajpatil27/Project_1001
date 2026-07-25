import os
import uuid
from pathlib import Path

import requests
from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.models.schemas import VoiceAssistantResponse
from app.services.chat_service import generate_customer_care_reply
from app.services.memory_service import add_message, get_conversation
from app.services.stt_service import speech_to_text
from app.services.tts_service import text_to_speech


router = APIRouter()

UPLOAD_DIR = "uploads"
GENERATED_AUDIO_DIR = "generated_audio"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(GENERATED_AUDIO_DIR, exist_ok=True)

ALLOWED_AUDIO_EXTENSIONS = {
    ".wav",
    ".mp3",
    ".m4a",
    ".ogg",
    ".flac",
    ".aiff",
}


@router.post(
    "/voice-assistant",
    response_model=VoiceAssistantResponse,
)
async def voice_assistant(
    session_id: str = Form(...),
    audio: UploadFile = File(...),
):
    extension = Path(audio.filename or "").suffix.lower()

    if extension not in ALLOWED_AUDIO_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported audio format.",
        )

    temporary_audio_path = os.path.join(
        UPLOAD_DIR,
        f"{uuid.uuid4()}{extension}",
    )

    generated_filename  = f"{uuid.uuid4()}.mp3"

    generated_audio_path = os.path.join(
        GENERATED_AUDIO_DIR,
        generated_filename,
    )

    try:
        # Save uploaded customer audio temporarily
        with open(temporary_audio_path, "wb") as file:
            file.write(await audio.read())

        # Step 1: Speech-to-Text
        transcription, language, probability = speech_to_text(
            temporary_audio_path
        )

        if not transcription:
            raise HTTPException(
                status_code=400,
                detail="No speech could be detected in the audio.",
            )

        # Step 2: Get previous conversation
        history = get_conversation(session_id)

        # Step 3: Generate AI reply using memory
        reply = generate_customer_care_reply(
            message=transcription,
            conversation_history=history,
        )

        # Step 4: Save conversation into memory
        add_message(
            session_id=session_id,
            role="user",
            content=transcription,
        )

        add_message(
            session_id=session_id,
            role="assistant",
            content=reply,
        )

        # Step 5: Convert AI reply into speech
        text_to_speech(
            text=reply,
            output_path=generated_audio_path,
        )

        return VoiceAssistantResponse(
            success=True,
            session_id=session_id,
            transcription=transcription,
            reply=reply,
            audio_url=f"/audio/{generated_filename}",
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

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Voice assistant failed: {error}",
        )

    finally:
        # Delete uploaded customer audio
        if os.path.exists(temporary_audio_path):
            os.remove(temporary_audio_path)