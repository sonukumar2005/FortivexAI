
from voice.tts import generate_voice
import os

text = "Hello! Welcome to our AI Sales Assistant. How can I help you today?"

audio_path = generate_voice(text)

print("Text:", text)
print("Audio generated:", audio_path)
print("File exists:", os.path.exists(audio_path))
