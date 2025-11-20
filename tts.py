# tts.py
import pyttsx3

class TTS:
    def __init__(self):
        self.engine = pyttsx3.init()
        # Optional: set properties (rate, volume, voice index)
        self.engine.setProperty('rate', 160)

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()
