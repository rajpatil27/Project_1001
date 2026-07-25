from pathlib import Path
import os
import subprocess
import uuid

from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse

from app.models.schemas import TextToSpeechRequest
from app.services.tts_service import text_to_speech


router = APIRouter()

AUDIO_OUTPUT_DIR = "generated_audio"
os.makedirs(AUDIO_OUTPUT_DIR, exist_ok=True)


def delete_audio_file(file_path: str) -> None:
    if os.path.exists(file_path):
        os.remove(file_path)


@router.post("/text-to-speech")
def create_speech(
    request: TextToSpeechRequest,
    background_tasks: BackgroundTasks,
):
    filename = f"{uuid.uuid4()}.aiff"
    output_path = os.path.join(AUDIO_OUTPUT_DIR, filename)

    try:
        text_to_speech(
            text=request.text,
            output_path=output_path,
        )

        background_tasks.add_task(
            delete_audio_file,
            output_path,
        )

        return FileResponse(
            path=output_path,
            media_type="audio/mpeg",
            filename="ai-response.mp3",
        )

    except subprocess.CalledProcessError as error:
        raise HTTPException(
            status_code=500,
            detail=f"Text-to-speech generation failed: {error.stderr}",
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {error}",
        )