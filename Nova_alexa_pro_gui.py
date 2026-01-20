import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import wikipedia
import os
import music_library
import datetime
import subprocess
import ctypes
import screen_brightness_control as sbc
import time
from PIL import ImageGrab
import holidays
import calendar



# ------------------- SETTINGS -------------------
recognizer = sr.Recognizer()
engine = pyttsx3.init()

weatherapi = "a5f7eb5ce2e6f96d6cd28f03771ef215"

DAVINCI_PATH = r"C:\Program Files\Blackmagic Design\DaVinci Resolve\Resolve.exe"

# Nova State (variable name kept untouched)
jarvis_awake = False
last_active_time = None
SLEEP_TIME = 600  # 10 minutes
calendar_mode = False   # 🔹 IMPORTANT

# ------------------- SPEAK FUNCTION -------------------
def speak(text):
    print("Nova:", text)
    engine.say(text)
    engine.runAndWait()

# ------------------- MEDIA CONTROL -------------------
def play_pause_media():
    ctypes.windll.user32.keybd_event(0xB3, 0, 0, 0)

def stop_media():
    ctypes.windll.user32.keybd_event(0xB2, 0, 0, 0)

# ------------------ BRIGHTNESS ------------------
def increase_brightness(step=10):
    current = sbc.get_brightness(display=0)[0]
    new = min(100, current + step)
    sbc.set_brightness(new)
    speak(f"Brightness increased to {new} percent")

def decrease_brightness(step=10):
    current = sbc.get_brightness(display=0)[0]
    new = max(0, current - step)
    sbc.set_brightness(new)
    speak(f"Brightness decreased to {new} percent")

def set_brightness(value):
    value = max(0, min(100, value))
    sbc.set_brightness(value)
    speak(f"Brightness set to {value} percent")

# ------------------- INTERNET CONTROL -------------------
def net_off():
    speak("Turning internet off")
    subprocess.call(
        'netsh interface set interface "Wi-Fi" admin=disable',
        shell=True
    )

def net_on():
    speak("Turning internet on")
    subprocess.call(
        'netsh interface set interface "Wi-Fi" admin=enable',
        shell=True
    )

# ------------------- WEATHER -------------------
def get_weather(city="Kolkata"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={weatherapi}&units=metric"
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        speak(f"The temperature in {city} is {temp} degree Celsius with {desc}.")
    else:
        speak("I could not fetch the weather.")


       # ------------------- HELPERS -------------------
def parse_month(month_input):
    month_input = month_input.lower().strip()
    if month_input.isdigit():
        return int(month_input)

    months = {
        "january": 1, "february": 2, "march": 3, "april": 4,
        "may": 5, "june": 6, "july": 7, "august": 8,
        "september": 9, "october": 10, "november": 11, "december": 12
    }
    return months.get(month_input)

def word_to_number(word):
    numbers = {
        "one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,
        "eight":8,"nine":9,"ten":10,"eleven":11,"twelve":12,
        "thirteen":13,"fourteen":14,"fifteen":15,"sixteen":16,
        "seventeen":17,"eighteen":18,"nineteen":19,"twenty":20,
        "twenty one":21,"twenty two":22,"twenty three":23,
        "twenty four":24,"twenty five":25,"twenty six":26,
        "twenty seven":27,"twenty eight":28,"twenty nine":29,
        "thirty":30,"thirty one":31
    }
    if word.isdigit():
        return int(word)
    return numbers.get(word.lower().strip())

# ------------------- CALENDAR FEATURE -------------------
def calendar_feature_fixed(command):
    global calendar_mode
    calendar_mode = True
    
    try:
        today = datetime.date.today()

        if "today" in command:
            user_date = today
        elif "tomorrow" in command:
            user_date = today + datetime.timedelta(days=1)
        elif "yesterday" in command:
            user_date = today - datetime.timedelta(days=1)
        else:
            speak("Tell me the date")
            with sr.Microphone() as source:
                 recognizer.adjust_for_ambient_noise(source, duration=0.5)
                 audio = recognizer.listen(source)

                 date = word_to_number(recognizer.recognize_google(audio))
            if date is None:
                speak("Invalid date")
                calendar_mode = False
                return

            speak("Tell me the month")
            with sr.Microphone() as source:
                audio = recognizer.listen(source)
                month = parse_month(recognizer.recognize_google(audio))
            if month is None:
                speak("Invalid month")
                calendar_mode = False
                return

            speak("Tell me the year")
            with sr.Microphone() as source:
                audio = recognizer.listen(source)
                year = word_to_number(recognizer.recognize_google(audio))
            if year is None:
                speak("Invalid year")
                calendar_mode = False
                return

            user_date = datetime.date(year, month, date)

        day = user_date.strftime("%A")
        india_holidays = holidays.India(years=user_date.year)

        if user_date in india_holidays:
            festival = india_holidays[user_date]
            speak(f"It is {day} and the festival is {festival}")
            try:
                speak(wikipedia.summary(festival, sentences=1))
            except:
                pass
        else:
            speak(f"It is {day} and there is no major festival")

    except:
        speak("Please repeat, I did not catch that")
        calendar_mode = False
        return   # ⬅️ IMPORTANT: stay in calendar mode


   


# ------------------- SCREENSHOT -------------------
def take_screenshot():
    folder = "screenshots"
    if not os.path.exists(folder):
        os.mkdir(folder)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = f"{folder}\\screenshot_{timestamp}.png"

    screenshot = ImageGrab.grab()
    screenshot.save(file_path)

    return file_path

# ------------------- FIND ROUTE -------------------
def find_route_between(source, destination):
    src = source.replace(" ", "+")
    dest = destination.replace(" ", "+")

    url = f"https://www.google.com/maps/dir/?api=1&origin={src}&destination={dest}"
    speak(f"Showing route from {source} to {destination}")
    webbrowser.open(url)





                                                    # ------------------- PROCESS COMMAND -------------------
def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")

    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")


    elif "open davinci" in c or "open davinci resolve" in c:
        if os.path.exists(DAVINCI_PATH):
            speak("Opening DaVinci Resolve")
            os.startfile(DAVINCI_PATH)
        else:
            speak("DaVinci Resolve is not installed")

    elif "pause video" in c or "pause song" in c:
        speak("Pausing")
        play_pause_media()

    elif "play video" in c or "play song" in c:
        speak("Playing")
        play_pause_media()

    elif "stop video" in c or "stop song" in c:
        speak("Stopping")
        stop_media()

    elif "internet off" in c or "net off" in c:
        net_off()

    elif "internet on" in c or "net on" in c:
        net_on()

    elif "time" in c:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")

    elif "weather" in c:
        speak("Which city?")
        with sr.Microphone() as source:
            audio = recognizer.listen(source)
            city = recognizer.recognize_google(audio)
            get_weather(city)

    elif "take screenshot" in c or "screenshot" in c:
        speak("Taking screenshot")
        take_screenshot()
        speak("Screenshot saved successfully")

    elif "calendar" in c or "calender" in c or "check date" in c:
        calendar_feature_fixed(c)
    

    elif c.startswith("play"):
        song = c.split(" ")[1]
        try:
            link = music_library.music[song]
            webbrowser.open(link)
        except KeyError:
            speak(f"Sorry, I don’t have {song} in my music library.")

    elif "increase brightness" in c:
        increase_brightness()

    elif "decrease brightness" in c:
        decrease_brightness()

    elif "set brightness" in c:
        try:
            value = int("".join(filter(str.isdigit, c)))
            set_brightness(value)
        except:
            speak("Please tell a valid brightness level")

    elif "find route" in c or "get direction" in c:
        try:
            speak("Tell me the starting location")
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source)
                start = recognizer.recognize_google(audio)

            speak("Tell me the destination")
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source)
                end = recognizer.recognize_google(audio)

            find_route_between(start, end)

        except sr.UnknownValueError:
            speak("I could not understand the locations")
        except Exception:
            speak("Something went wrong while finding the route")


   # System Control
    elif "shutdown" in c:
        speak("Shutting down your system.")
        os.system("shutdown /s /t 5")
    elif "restart" in c:
        speak("Restarting your system.")
        os.system("shutdown /r /t 5")
    elif "open notepad" in c:
        os.system("notepad")
    elif "open calculator" in c:
        os.system("calc")

   

    elif "wikipedia" in c:
        topic = c.replace("wikipedia", "").strip()
        try:
           summary = wikipedia.summary(topic, sentences=2)
           speak(summary)
        except:
            speak("I could not find that on Wikipedia.")

    elif "open notepad" in c:
      os.system("notepad")

    elif "open calculator" in c:
        os.system("calc")

    elif "go to sleep" in c:
        global jarvis_awake
        jarvis_awake = False
        speak("Going to sleep")

    else:
        speak("Sorry, I didn't understand that.")

# ------------------- MAIN LOOP -------------------
if __name__ == "__main__":
    speak("Nova initialized. Say Nova to wake me up.")

    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source)

            text = recognizer.recognize_google(audio).lower()
            print("You:", text)
            current_time = time.time()

            if not jarvis_awake:
                if "nova" in text:
                    jarvis_awake = True
                    last_active_time = current_time
                    speak("Nova is listening")
                continue
            if jarvis_awake and not calendar_mode:
                last_active_time = current_time
                processCommand(text)

            if jarvis_awake and (current_time - last_active_time > SLEEP_TIME):
                jarvis_awake = False
                speak("Going to sleep")

        except sr.UnknownValueError:
            pass
        except Exception as e:
            print("Error:", e)

























