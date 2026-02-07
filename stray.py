from pystray import Icon, Menu, MenuItem
from PIL import Image
from login import open_login
from db import get_current_user, logout_current_user
import threading
from assistant import start_assistant , stop_assistant
from weather import open_weather


# Function for tray menu
def show_login(icon, item):
    open_login()  # Tkinter must run in main thread

def logout(icon, item):
    logout_current_user()
    stop_assistant()
    icon.stop()
    open_login()
    start_tray()

def exit_app(icon, item):
    stop_assistant()
    icon.stop()


# Tray icon creation function
def start_tray():
    image = Image.new("RGB", (64, 64), "blue")
    menu = Menu(
        MenuItem("Login", show_login),
        MenuItem("Logout", logout),
        MenuItem("Exit", exit_app)
    )
    icon = Icon("Jarvis", image, "Jarvis Assistant", menu)
    icon.run_detached()  # ← This is the key change

# Main execution
if __name__ == "__main__":
    user = get_current_user()
    if user:
        print(f"Welcome back, {user}!")
        threading.Thread(target=start_assistant, daemon=True).start()
        start_tray()
    else:
        open_login()
        start_tray()

