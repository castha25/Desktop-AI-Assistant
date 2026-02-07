import speech_recognition as sr
import pyttsx3
import os

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
    try:
        return r.recognize_google(audio).lower()
    except:
        return ""

def jarvis():
    command = listen_command()

    if "lock" in command:
        speak("Locking the system")
        os.system("rundll32.exe user32.dll,LockWorkStation")

    elif "shutdown" in command:
        speak("Shutting down the system")
        os.system("shutdown /s /t 5")

jarvis()
