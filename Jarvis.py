from Brain.Brain import brain
from STT.stt import listen
from TTS.tts import speak
from Open_App.openapp import OpenApp
from Web_Open.web_open import open_WEB

while True:
    text = listen()
    text = str(text).lower()
    if "jarvis" in text:
        speak(brain(text))
    if "open" in text and "website" in text:
        text = text.replace("open","")
        text = text.replace("website","")
        open_WEB(text)
    if "open" in text:
        text = text.replace("open","")
        OpenApp(text)
    if "bye" in text:
        speak("Goodbye Sir")
        break
    else:
        pass