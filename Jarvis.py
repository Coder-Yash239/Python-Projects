import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI

# ----------------------------
# INITIAL SETUP
# ----------------------------

recognizer = sr.Recognizer()

engine = pyttsx3.init()

# Optional: Change voice speed
engine.setProperty('rate', 170)

# Optional: Set volume
engine.setProperty('volume', 1.0)

newsapi = "YOUR_NEWS_API_KEY"
openai_api = "YOUR_OPENAI_API_KEY"


# ----------------------------
# SPEAK FUNCTION
# ----------------------------

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


# ----------------------------
# AI FUNCTION
# ----------------------------

def aiProcess(command):

    client = OpenAI(
        api_key=openai_api
    )

    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You are a virtual assistant named Jarvis skilled in general tasks like Alexa. Give short and smart responses."
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )

    return completion.choices[0].message.content


# ----------------------------
# COMMAND PROCESSING
# ----------------------------

def processCommand(c):

    c = c.lower()

    # OPEN WEBSITES
    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    # PLAY MUSIC
    elif c.startswith("play"):

        try:
            song = c.split(" ")[1]

            link = musicLibrary.music[song]

            speak(f"Playing {song}")

            webbrowser.open(link)

        except:
            speak("Song not found")

    # NEWS
    elif "news" in c:

        speak("Fetching latest news")

        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"

        r = requests.get(url)

        if r.status_code == 200:

            data = r.json()

            articles = data.get('articles', [])

            for article in articles[:5]:
                speak(article['title'])

        else:
            speak("Unable to fetch news")

    # AI RESPONSE
    else:

        output = aiProcess(c)

        speak(output)


# ----------------------------
# MAIN PROGRAM
# ----------------------------

if __name__ == "__main__":

    speak("Initializing Jarvis")

    while True:

        try:

            with sr.Microphone() as source:

                print("Listening for wake word...")

                recognizer.adjust_for_ambient_noise(source, duration=0.5)

                audio = recognizer.listen(
                    source,
                    timeout=3,
                    phrase_time_limit=2
                )

            word = recognizer.recognize_google(audio)

            print("You said:", word)

            # WAKE WORD
            if word.lower() == "jarvis":

                speak("Yes Sir")

                with sr.Microphone() as source:

                    print("Jarvis Active...")

                    recognizer.adjust_for_ambient_noise(source, duration=0.5)

                    audio = recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=5
                    )

                command = recognizer.recognize_google(audio)

                print("Command:", command)

                processCommand(command)

        except sr.WaitTimeoutError:
            pass

        except sr.UnknownValueError:
            pass

        except Exception as e:
            print("Error:", e)