
from voice.stt import transcribe_audio

audio_path = r"data\response.mp3"

text = transcribe_audio(audio_path)

print("\nRecognised Speech:")
print(text)
