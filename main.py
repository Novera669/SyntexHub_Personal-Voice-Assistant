import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import os

# Initialize recognizer
listener = sr.Recognizer()

# 🔊 Speak function (stable)
def speak(text):
    print("Assistant:", text)
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.say(text)
    engine.runAndWait()

# 🎤 Listen function
def listen():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source, duration=0.5)
            voice = listener.listen(source, timeout=3, phrase_time_limit=5)
            command = listener.recognize_google(voice)
            return command.lower()
    except:
        return ""

# 🧠 Assistant logic
def run_assistant():
    command = listen()

    if command == "":
        return

    print("You said:", command)

    # 🧹 Clean input
    command = command.replace("please", "")
    command = command.replace("can you", "")
    command = command.replace("could you", "")

    # ⏰ TIME
    if "time" in command:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"It is {current_time} right now")

    # 📺 YOUTUBE
    elif "youtube" in command:
        speak("Opening YouTube for you")
        webbrowser.open("https://youtube.com")

    # 🔍 SEARCH
    elif "search" in command:
        query = command.replace("search", "").replace("for", "").strip()

        if query == "":
            speak("What should I search?")
        else:
            speak(f"Searching for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")

    # 📚 WIKIPEDIA
    elif "wikipedia" in command:
        topic = command.replace("wikipedia", "").strip()

        if topic == "":
            speak("What topic should I look for?")
        else:
            try:
                result = wikipedia.summary(topic, sentences=2)
                speak(result)
            except:
                speak("I could not find that")

    # 📝 NOTEPAD (FIXED)
    elif "notepad" in command:
        speak("Opening Notepad")
        os.startfile("notepad.exe")

    # 👋 GREETING
    elif "hello" in command:
        speak("Hey! What can I do for you?")

    # ❌ EXIT
    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        exit()

    # 🔥 DEFAULT SMART SEARCH
    else:
        speak(f"Searching for {command}")
        webbrowser.open(f"https://www.google.com/search?q={command}")

# 🔁 Run continuously
while True:
    run_assistant()