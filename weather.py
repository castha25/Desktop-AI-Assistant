import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "c762f2eae7db32b1bb1eedcc6694074c"
city_entry = None
location_label = None
condition_label = None
temp_label = None
details_label = None
root = None

def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showerror("Error", "Enter a city name")
        return

    url = "http://api.weatherstack.com/current"
    params = {
        "access_key": API_KEY,
        "query": city
    }

    try:
        data = requests.get(url, params=params).json()

        if "current" not in data:
            messagebox.showerror("Error", "City not found")
            return

        # Update labels
        location_label.config(
            text=f"{data['location']['name'].upper()}, {data['location']['country'].upper()}"
        )
        condition = data['current']['weather_descriptions'][0].upper()

        # Set emoji based on condition
        icon = ""
        if "SUN" in condition or "CLEAR" in condition:
            icon = "☀️"
        elif "DRIZZLE" in condition:
            icon = "🌦️"
        elif "RAIN" in condition:
            icon = "🌧️"
        elif "SNOW" in condition:
            icon = "❄️"
        elif "CLOUD" in condition:
            icon = "☁️"
        elif "FOG" in condition or "MIST" in condition:
            icon = "🌫️"

        # Update condition label with emoji
        condition_label.config(text=f"{icon} {condition}")

        temp_label.config(text=f"{data['current']['temperature']}°")
        details_label.config(
            text=(
                f"Humidity     {data['current']['humidity']} %\n"
                f"Wind Speed   {data['current']['wind_speed']} km/h\n"
                f"Pressure     {data['current']['pressure']} mb\n"
                f"Feels Like   {data['current']['feelslike']} °C\n"
                f"UV Index     {data['current']['uv_index']}"
            )
        )

    except Exception as e:
        messagebox.showerror("Error", f"Failed to fetch weather data\n{e}")


# ---------------- GUI ---------------- #
def open_weather():
    global root, city_entry, location_label, condition_label, temp_label, details_label

    root = tk.Tk()
    root.title("Weather")
    root.geometry("500x550")
    root.configure(bg="#eef2f6")
    root.resizable(False, False)

    card = tk.Frame(root, bg="white")
    card.place(relx=0.5, rely=0.5, anchor="center", width=380, height=480)

    city_entry = tk.Entry(card, font=("Helvetica", 12), bd=0, justify="center", fg="#333")
    city_entry.place(x=50, y=20, width=280)
    tk.Frame(card, bg="#ddd", height=1).place(x=50, y=42, width=280)

    tk.Button(card, text="Search", font=("Helvetica", 10),
              bg="white", fg="#555", bd=0, command=get_weather).place(x=160, y=50)

    location_label = tk.Label(card, text="CITY, COUNTRY", font=("Helvetica", 12), fg="#666", bg="white")
    location_label.place(relx=0.5, y=90, anchor="center")

    condition_label = tk.Label(card, text="WEATHER CONDITION", font=("Helvetica", 14), fg="#222", bg="white")
    condition_label.place(relx=0.5, y=150, anchor="center")

    temp_label = tk.Label(card, text="--°", font=("Helvetica", 44), fg="#222", bg="white")
    temp_label.place(relx=0.5, y=220, anchor="center")

    tk.Frame(card, bg="#eee", height=1).place(x=30, y=300, width=320)

    details_label = tk.Label(card,
        text="Humidity -- %\nWind Speed -- km/h\nPressure -- mb\nFeels Like -- °C\nUV Index --",
        font=("Helvetica", 10), fg="#555", bg="white", justify="left", anchor="w")
    details_label.place(x=50, y=310)

    root.mainloop()