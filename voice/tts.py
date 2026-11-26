
from gtts import gTTS

def generate_voice(text, output_path="data/response.mp3"):

    speech = gTTS(
        text=text,
        lang="en"   
    )

    speech.save(output_path)

    return output_path