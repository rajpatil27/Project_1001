import os
import subprocess
import tempfile


def text_to_speech(text: str, output_path: str) -> str:
    with tempfile.NamedTemporaryFile(suffix=".aiff", delete=False) as temp:
        temp_aiff = temp.name

    try:
        # Generate AIFF
        subprocess.run(
            [
                "say",
                "-v",
                "Samantha",
                "-o",
                temp_aiff,
                text,
            ],
            check=True,
        )

        # Convert AIFF → MP3
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                temp_aiff,
                output_path,
            ],
            check=True,
        )

        return output_path

    finally:
        if os.path.exists(temp_aiff):
            os.remove(temp_aiff)