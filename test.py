# test_tts.py

import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty("voices")

for voice in voices:
    print(voice.name)

engine.say("Hello Konda")
engine.runAndWait()