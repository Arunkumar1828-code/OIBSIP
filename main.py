
import speech_recognition as sr
import pyttsx3
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus

# Initialize VINAY voice engine
engine = pyttsx3.init()
engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)


def speak(text):
    print("VINAY:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        command = recognizer.recognize_google(audio)
        print("YOU:", command)
        return command.lower()

    except sr.WaitTimeoutError:
        speak("I did not hear anything.")
    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
    except OSError:
        speak("Please check your microphone.")

    return ""


def process_command(command):

    if "hello" in command:
        speak("Hello! Nice to meet you.")

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif "date" in command:
        today = datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + today)

    elif "youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command or "search" in command:
        query = command.replace("search", "")
        query = query.replace("google", "").strip()

        if query:
            speak("Searching Google for " + query)
            webbrowser.open(
                "https://www.google.com/search?q=" + quote_plus(query)
            )
        else:
            speak("Please tell me what to search.")

    elif "open github" in command:
        speak("Opening GitHub.")
        webbrowser.open("https://github.com")

    elif "open gmail" in command:
        speak("Opening Gmail.")
        webbrowser.open("https://mail.google.com")

    elif "open facebook" in command:
        speak("Opening Facebook.")
        webbrowser.open("https://www.facebook.com")

    elif "open google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")

    elif "help" in command:
        speak(
            "You can ask me for the time, date, "
            "open YouTube, search Google, or open websites."
        )

    elif "stop" in command or "exit" in command or "goodbye" in command:
        speak("Goodbye! VINAY is shutting down.")
        return False

    else:
        speak("I am still learning this command.")

    return True


def run_assistant():

    speak("Hello! I am VINAY, your personal voice assistant.")
    speak("How can I help you?")
    speak("Say help to hear my available commands.")

    running = True

    while running:
        command = listen()

        if command:
            running = process_command(command)


if __name__ == "__main__":
    try:
        run_assistant()
    except KeyboardInterrupt:
        print("\nVINAY stopped by user.")
    finally:
        engine.stop()
