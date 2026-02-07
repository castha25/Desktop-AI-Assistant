import speech_recognition as sr
import pyttsx3
import pyautogui
import time

# Initialize TTS
engine = pyttsx3.init()
engine.setProperty("rate", 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Listen to voice
def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

# Control volume using keyboard shortcuts
def control_volume(command):
    if "volume up" in command or "increase volume" in command:
        pyautogui.press("volumeup")
        speak("Volume increased")
    elif "volume down" in command or "decrease volume" in command:
        pyautogui.press("volumedown")
        speak("Volume decreased")
    elif "mute" in command:
        pyautogui.press("volumemute")
        speak("Volume muted/unmuted")
    else:
        speak("Command not recognized for volume")

# Main
def jarvis():
    command = listen_command()
    control_volume(command)

jarvis()
