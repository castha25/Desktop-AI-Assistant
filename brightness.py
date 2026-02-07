import speech_recognition as sr
import pyttsx3
import screen_brightness_control as sbc
import re

engine = pyttsx3.init()
engine.setProperty("rate", 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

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

def control_brightness(command):
    try:
        if "increase brightness" in command or "brightness up" in command:
            current = sbc.get_brightness()[0]
            new = min(current + 10, 100)
            sbc.set_brightness(new)
            
        elif "decrease brightness" in command or "brightness down" in command:
            current = sbc.get_brightness()[0]
            new = max(current - 10, 0)
            sbc.set_brightness(new)
            
        elif "set brightness to" in command:
            match = re.search(r'\d+', command)
            if match:
                value = int(match.group())
                value = max(0, min(value, 100))
                sbc.set_brightness(value)
            else:
                pass  # Invalid input, do nothing silently
        else:
            pass  # Command not recognized, do nothing silently
    except Exception as e:
        print("Unable to change brightness:", e)

def jarvis():
    command = listen_command()
    control_brightness(command)

jarvis()
