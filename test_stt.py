from faster_whisper import WhisperModel


def transcribe_audio(audio_path: str) -> None:
    print("Loading STT model...")

    model = WhisperModel(
        "small",
        device="cpu",
        compute_type="int8",
    )

    print("Transcribing audio...")

    segments, info = model.transcribe(
        audio_path,
        beam_size=5,
    )

    complete_text = " ".join(
        segment.text.strip() for segment in segments
    )

    print("\nDetected language:", info.language)
    print("Language probability:", round(info.language_probability, 2))
    print("Transcribed text:", complete_text)


if __name__ == "__main__":
    transcribe_audio("test_audio.wav")