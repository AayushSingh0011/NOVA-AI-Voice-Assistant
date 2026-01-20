# import pyttsx3

# engine = pyttsx3.init()
# engine.say("Hello Aayush, pyttsx3 is now working correctly.")
# engine.runAndWait()
import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")

for idx, voice in enumerate(voices):
    print(f"Voice {idx}: {voice.name} ({voice.id})")

engine.say("Testing Jarvis voice")
engine.runAndWait()
