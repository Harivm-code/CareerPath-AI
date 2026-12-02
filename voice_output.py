import tempfile
from gtts import gTTS

def create_speech(text, language="English"):
    # gTTS requires an internet connection but does not require an API key.
    lang_code = "kn" if language.lower() == "kannada" else "en"
    clean_text = text[:4000]
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as audio:
        path = audio.name
    gTTS(text=clean_text, lang=lang_code, slow=False).save(path)
    return path
