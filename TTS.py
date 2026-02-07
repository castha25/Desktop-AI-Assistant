from gtts import gTTS
from playsound import playsound

tts = gTTS(" Welcome to your Smart Desktop Assistant- JARVIS ", lang="en")
tts.save("welcome.mp3")
playsound("welcome.mp3")