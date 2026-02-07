import os
import subprocess
import datetime
import webbrowser
import speech_recognition as sr
from PIL import ImageGrab
from weather import  open_weather 
import pyttsx3                           
import screen_brightness_control as sbc  
import pyautogui                         
import time  


class WindowsAssistant:
    def volume_up(self):
         pyautogui.press("volumeup")
         self.speak("Volume increased")

    def volume_down(self):
         pyautogui.press("volumedown") 
         self.speak("Volume decreased")

    def volume_mute(self):
         pyautogui.press("volumemute")
         self.speak("Volume muted")

    def lock_screen(self):
        self.speak("Locking the system")
        os.system("rundll32.exe user32.dll,LockWorkStation")

    def brightness_up(self):
        try:
            current = sbc.get_brightness()[0]
            new = min(current + 20, 100)
            sbc.set_brightness(new)
            self.speak("Brightness increased")
        except:
            print("Brightness failed")

    def brightness_down(self):
        try:
            current = sbc.get_brightness()[0]
            new = max(current - 20, 0)
            sbc.set_brightness(new)
            self.speak("Brightness decreased")
        except:
            print("Brightness failed")
    def __init__(self):
        self.running = True
        self.engine = pyttsx3.init()           
        self.engine.setProperty("rate", 160)
        self.commands = {
            "open notepad": self.open_notepad,
            "open calculator": self.open_calculator,
            "open paint": self.open_paint,
            "open camera": self.open_camera,
            "open browser": self.open_browser,
            "open command prompt": self.open_cmd,
            "open file explorer": self.open_explorer,
            "take screenshot": self.take_screenshot,
            "what time is it": self.current_time,
            "what day is it": self.current_date,
            "shutdown": self.shutdown,
            "open weather": self.open_weather_gui,
            "tell me weather": self.open_weather_gui,
            "volume up": self.volume_up,
            "volume down": self.volume_down,
            "mute": self.volume_mute,
            "lock screen": self.lock_screen,
            "brightness up": self.brightness_up,
            "brightness down": self.brightness_down,
            "exit": self.exit_app
        }

        self.recognizer = sr.Recognizer()
    def speak(self, text):     # NEW - FROM YOUR MODULES
     self.engine.say(text)
     self.engine.runAndWait()
    # ------------ Command Functions ------------ #
    def open_notepad(self):
        subprocess.Popen("notepad.exe")

    def open_calculator(self):
        subprocess.Popen("calc.exe")

    def open_paint(self):
        subprocess.Popen("mspaint.exe")

    def open_camera(self):
        subprocess.Popen("start microsoft.windows.camera:", shell=True)

    def open_browser(self):
        webbrowser.open("https://www.google.com")

    def open_cmd(self):
        subprocess.Popen("cmd.exe")

    def open_explorer(self):
        subprocess.Popen("explorer.exe")

    def take_screenshot(self):
        os.makedirs("screenshots", exist_ok=True)
        filename = f"screenshots/screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        ImageGrab.grab().save(filename)
        print(f"Saved: {filename}")

    def current_time(self):
        print(datetime.datetime.now().strftime('%I:%M %p'))

    def current_date(self):
        print(datetime.datetime.now().strftime('%A, %B %d, %Y'))

    def shutdown(self):
        os.system("shutdown /s /t 5")

    def open_weather_gui(self):
        open_weather()



    def exit_app(self):
        print("Stopping assistant...")
        self.running = False

    def show_commands(self):
        for cmd in self.commands:
            print(" -", cmd)

    # ------------ Speech Recognition ------------ #
    def listen_command(self):
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source)
                return self.recognizer.recognize_google(audio).lower()
        except:
            return ""
    
    def handle_command(self, command: str):
        if command.startswith("tell weather of"):
            city = command.replace("tell weather of", "").strip()
            if not city:
                print("Please say a city name.")
                return True

            from weather import show_weather_for_city
            show_weather_for_city(city)
            return True

        return False
 

    # ------------ Main Loop ------------ #
    def run(self):
        print("🎙️ Assistant started")

        while self.running:
            command = self.listen_command()
            if not command:
                continue

            if command == "help":
                self.show_commands()
            elif self.handle_command(command):
                continue
            elif command in self.commands:
                self.commands[command]()


assistant_instance = None

def start_assistant():
    global assistant_instance
    assistant_instance = WindowsAssistant()
    assistant_instance.run()

def stop_assistant():
    global assistant_instance
    if assistant_instance:
        assistant_instance.running = False

