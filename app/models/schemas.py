from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        description="Customer message",
    )


class ChatResponse(BaseModel):
    success: bool
    reply: str


class VoiceChatResponse(BaseModel):
    success: bool
    transcription: str
    reply: str


class TextToSpeechRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Text that should be converted into speech",
    )


class MemoryChatRequest(BaseModel):
    session_id: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Unique conversation session ID",
    )

    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Customer message",
    )


class MemoryChatResponse(BaseModel):
    success: bool
    session_id: str
    reply: str


class VoiceAssistantResponse(BaseModel):
    success: bool
    session_id: str
    transcription: str
    reply: str
    audio_url: str