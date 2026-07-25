from faster_whisper import WhisperModel

print("Loading STT model...")

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8",
)

print("STT model loaded.")


def speech_to_text(audio_path: str):
    """
    Convert speech from an audio file into text.

    Args:
        audio_path (str): Path to the audio file.

    Returns:
        tuple:
            transcription (str)
            language (str)
            language_probability (float)
    """

    segments, info = model.transcribe(
        audio_path,
        beam_size=5,
    )

    transcription = " ".join(
        segment.text.strip()
        for segment in segments
    ).strip()

    return (
        transcription,
        info.language,
        round(info.language_probability, 2),
    )