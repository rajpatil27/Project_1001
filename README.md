# 🎙️ Project_1001 – AI Voice Customer Support Assistant

> An end-to-end AI-powered voice customer support backend built with FastAPI, Faster Whisper, Ollama (Gemma 2), conversation memory, and Text-to-Speech.

---

## 📌 Overview

Project_1001 is an AI-based voice assistant designed to automate customer support interactions.

The system accepts a customer's voice query, converts it into text, processes the query using a Large Language Model (LLM), remembers previous conversations, generates an intelligent response, converts that response back into speech, and returns both text and audio.

This project demonstrates how multiple AI technologies can be integrated into a single real-world backend application.

---

# 🚀 Features

### 🎤 Speech-to-Text (STT)

- Upload customer audio
- Converts speech into text using Faster Whisper
- Supports multiple audio formats

---

### 🤖 AI Customer Support

- Uses Gemma 2 running locally with Ollama
- Generates natural customer support responses
- Works completely offline

---

### 🧠 Conversation Memory

- Session-based conversation history
- AI remembers previous messages
- Produces more natural follow-up responses

---

### 🔊 Text-to-Speech (TTS)

- Converts AI responses into speech
- Generates MP3 audio output
- Uses macOS `say` command with FFmpeg conversion

---

### 🎧 Complete Voice Assistant

Single API call performs:

- Speech-to-Text
- Memory Retrieval
- AI Response Generation
- Text-to-Speech

---

# 🏗️ System Architecture

```
                Customer
                   │
                   ▼
          Upload Voice Recording
                   │
                   ▼
        Faster Whisper (Speech-to-Text)
                   │
                   ▼
         Session Conversation Memory
                   │
                   ▼
         Gemma 2 (Ollama Local LLM)
                   │
                   ▼
        Text-to-Speech Generation
                   │
                   ▼
            MP3 Audio Response
```

---

# 📂 Project Structure

```
Project_1001/
│
├── app/
│   ├── main.py
│   │
│   ├── routers/
│   │   ├── chat.py
│   │   ├── memory_chat.py
│   │   ├── speech_to_text.py
│   │   ├── text_to_speech.py
│   │   ├── voice_chat.py
│   │   └── voice_assistant.py
│   │
│   ├── services/
│   │   ├── chat_service.py
│   │   ├── memory_service.py
│   │   ├── stt_service.py
│   │   └── tts_service.py
│   │
│   └── models/
│       └── schemas.py
│
├── uploads/
├── generated_audio/
├── requirements.txt
└── README.md
```

---

# ⚙️ Technology Stack

| Category | Technology |
|-----------|------------|
| Backend | FastAPI |
| Language | Python |
| Speech Recognition | Faster Whisper |
| LLM | Gemma 2 |
| LLM Runtime | Ollama |
| Memory | Python Session Memory |
| Text-to-Speech | macOS `say` |
| Audio Conversion | FFmpeg |
| API Testing | Swagger UI |

---

# 🔌 API Endpoints

| Method | Endpoint | Description |
|----------|----------|-------------|
| GET | `/` | Health Check |
| POST | `/speech-to-text` | Convert speech into text |
| POST | `/chat` | Chat with AI |
| POST | `/memory-chat` | Chat with conversation memory |
| GET | `/memory-chat/{session_id}` | View conversation history |
| DELETE | `/memory-chat/{session_id}` | Clear conversation history |
| POST | `/text-to-speech` | Convert text into speech |
| POST | `/voice-chat` | Speech → AI Response |
| POST | `/voice-assistant` | Complete Voice Assistant Pipeline |

---

# ▶️ Running the Project

## Clone Repository

```bash
git clone https://github.com/rajpatil27/Project_1001.git
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download:

https://ollama.com

Pull Gemma 2:

```bash
ollama pull gemma2:2b
```

Start Ollama:

```bash
ollama serve
```

---

## Run FastAPI

```bash
python -m uvicorn app.main:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# 🧪 Example Workflow

1. Upload an audio file.

↓

2. Faster Whisper converts speech into text.

↓

3. Conversation history is retrieved.

↓

4. Gemma 2 generates an intelligent response.

↓

5. Response is converted into MP3.

↓

6. User receives both text and audio.

---

# 📸 Demo

Example conversation:

Customer:

> My internet is not working.

↓

AI:

> Please restart your router and check the Internet indicator.

↓

Customer:

> I already restarted it.

↓

AI:

> Since you've already restarted the router, let's check the router's Internet light and verify the cable connection.

---

# 🎯 Current Status

## ✅ Completed

- Speech-to-Text
- AI Chat
- Session Memory
- Text-to-Speech
- Voice Assistant API
- Modular FastAPI Architecture
- Swagger Documentation

---

# 🚧 Planned Features

- Retrieval-Augmented Generation (RAG)
- Company Knowledge Base
- Multi-Agent Customer Support
- PostgreSQL Conversation Storage
- JWT Authentication
- React Frontend
- Real-Time Voice Streaming
- Docker Support
- Cloud Deployment

---

# 💡 Learning Outcomes

This project demonstrates practical experience with:

- AI Application Development
- FastAPI Backend Development
- REST API Design
- Large Language Models
- Speech Processing
- Conversation Memory
- Text-to-Speech
- Modular Software Architecture

---

# 👨‍💻 Author

**Raj Thombre**

GitHub: https://github.com/rajpatil27

LinkedIn: https://www.linkedin.com/in/rajthombre/

---

# ⭐ Future Vision

Project_1001 aims to evolve into a complete enterprise-grade AI customer support platform capable of handling voice conversations, retrieving company knowledge using RAG, routing requests to specialized AI agents, and integrating with real-world business systems.
