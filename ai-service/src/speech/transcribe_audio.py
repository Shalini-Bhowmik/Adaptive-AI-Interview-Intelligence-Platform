

from transformers import pipeline
from pathlib import Path

print("Loading Whisper model...")

speech_recognizer = pipeline(
    task="automatic-speech-recognition",
    model="openai/whisper-small.en",
    device=-1
)

print("Whisper model loaded successfully!")


def transcribe_audio(audio_path):
    audio_path = Path(audio_path)

    if not audio_path.exists():
        raise FileNotFoundError(
            f"Audio file not found: {audio_path}"
        )

    result = speech_recognizer(str(audio_path))
    return result["text"].strip()


if __name__ == "__main__":
    audio_file = "sample_answer.wav"

    print("\nTranscribing audio...")

    transcription = transcribe_audio(audio_file)

    print("\n========== TRANSCRIPTION ==========")
    print(transcription)
    print("===================================")