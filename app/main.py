from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers.chat import router as chat_router
from app.routers.memory_chat import router as memory_chat_router
from app.routers.stt import router as stt_router
from app.routers.tts import router as tts_router
from app.routers.voice_assistant import router as voice_assistant_router
from app.routers.voice_chat import router as voice_chat_router


app = FastAPI(
    title="Project_1001 API",
    description="Complete AI customer-care voice assistant",
    version="6.0.0",
)


app.mount(
    "/audio",
    StaticFiles(directory="generated_audio"),
    name="audio",
)


app.include_router(stt_router)
app.include_router(chat_router)
app.include_router(voice_chat_router)
app.include_router(tts_router)
app.include_router(memory_chat_router)
app.include_router(voice_assistant_router)


@app.get("/")
def home():
    return {
        "message": "Project_1001 API is running"
    }