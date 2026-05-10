import webbrowser
import pyttsx3
import requests
from openai import OpenAI

# -------------------------
# API KEYS
# -------------------------

OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
NEWS_API_KEY = "YOUR_NEWS_API_KEY"

# -------------------------
# TEXT TO SPEECH
# -------------------------

engine = pyttsx3.init()

engine.setProperty('rate', 170)
engine.setProperty('volume', 1)

def speak(text):
    print(f"\nJarvis: {text}\n")
    engine.say(text)
    engine.runAndWait()

# -------------------------
# OPENAI SETUP
# -------------------------

client = OpenAI(api_key=OPENAI_API_KEY)

# -------------------------
# MUSIC LIBRARY
# -------------------------

music = {
    "believer": "https://www.youtube.com/watch?v=7wtfhZwyrcc",
    "alone": "https://www.youtube.com/watch?v=1-xGerv5FOk",
    "faded": "https://www.youtube.com/watch?v=60ItHLz5WEA"
}

# -------------------------
# AI CHAT
# -------------------------

def aiProcess(command):

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You are Jarvis, a smart AI assistant. Give short responses."
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )

    return response.choices[0].message.content

# -------------------------
# COMMAND PROCESSOR
# -------------------------

def processCommand(command):

    command = command.lower()

    # OPEN WEBSITES
    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    # PLAY MUSIC
    elif command.startswith("play"):

        try:
            song = command.split(" ")[1]

            if song in music:
                speak(f"Playing {song}")
                webbrowser.open(music[song])

            else:
                speak("Song not found")

        except:
            speak("Please say the song name correctly")

    # NEWS
    elif "news" in command:

        speak("Fetching latest news")

        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            articles = data.get("articles", [])

            for article in articles[:5]:
                speak(article["title"])

        else:
            speak("Unable to fetch news")

    # EXIT
    elif command == "exit":
        speak("Goodbye Sir")
        exit()

    # AI CHAT
    else:

        reply = aiProcess(command)

        speak(reply)

# -------------------------
# MAIN PROGRAM
# -------------------------

speak("Initializing Jarvis")

while True:

    user_command = input("You: ")

    processCommand(user_command)