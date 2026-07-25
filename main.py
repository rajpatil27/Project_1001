from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from faster_whisper import WhisperModel


app = FastAPI(
    title="Project_1001 STT API",
    version="1.0.0",
)

UPLOAD_FOLDER = Path("uploads")
UPLOAD_FOLDER.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {".wav", ".mp3", ".m4a", ".webm", ".ogg"}

print("Loading STT model...")

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8",
)

print("STT model loaded.")


@app.get("/")
def home():
    return {
        "message": "Project_1001 STT API is running"
    }


@app.post("/speech-to-text")
async def speech_to_text(
    audio: UploadFile = File(...)
):
    original_filename = audio.filename or "audio.wav"
    file_extension = Path(original_filename).suffix.lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported audio format",
        )

    temporary_filename = (
        f"{uuid4()}{file_extension}"
    )

    temporary_path = UPLOAD_FOLDER / temporary_filename

    try:
        audio_content = await audio.read()

        if not audio_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded audio file is empty",
            )

        temporary_path.write_bytes(audio_content)

        segments, info = model.transcribe(
            str(temporary_path),
            beam_size=5,
        )

        transcription = " ".join(
            segment.text.strip()
            for segment in segments
        ).strip()

        if not transcription:
            raise HTTPException(
                status_code=422,
                detail="No speech could be detected",
            )

        return {
            "success": True,
            "text": transcription,
            "language": info.language,
            "language_probability": round(
                info.language_probability,
                2,
            ),
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Transcription failed: {str(error)}",
        )

    finally:
        if temporary_path.exists():
            temporary_path.unlink()