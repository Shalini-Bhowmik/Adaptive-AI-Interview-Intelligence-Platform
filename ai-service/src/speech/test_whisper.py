from transformers import pipeline

print("Loading Whisper model...")

speech_recognizer = pipeline(
    task="automatic-speech-recognition",
    model="openai/whisper-tiny.en",
    device=-1
)

print("Whisper model loaded successfully!")
print("Model is ready for speech-to-text conversion.")