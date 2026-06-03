#Rayan#

import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import datetime
import sounddevice as sd
import keyboard
from scipy.io.wavfile import write

print(sd.query_devices())


AI_NAME = "RAYAN"



engine = pyttsx3.init()

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 175)

def speak(text):

    print(f"\n{AI_NAME}: {text}")

    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

def listen():

    fs = 44100
    seconds = 5

    print("\nListening... Speak now")

    try:

        # RECORD AUDIO
        recording = sd.rec(
            int(seconds * fs),
            samplerate=fs,
            channels=1,
            dtype='int16'
        )

        sd.wait()

        # SAVE AUDIO
        write("voice.wav", fs, recording)

        # READ AUDIO
        with sr.AudioFile("voice.wav") as source:

            recognizer.adjust_for_ambient_noise(source, duration=0.2)

            audio = recognizer.record(source)

        # RECOGNIZE
        command = recognizer.recognize_google(audio)

        print(f"\nYOU SAID: {command}")

        return command.lower()

    except sr.UnknownValueError:

        print("Could not understand audio")

        return ""

    except sr.RequestError:

        print("Internet connection problem")

        return ""

    except Exception as e:

        print("ERROR:", e)

        return ""

def open_anything(command):

    app_name = command.replace("open", "").strip()

    try:

        # WINDOWS SMART OPEN
        os.system(f'start "" "{app_name}"')

        speak(f"Opening {app_name}")

    except:

        speak("Could not open application")


def search_file(filename):

    speak(f"Searching for {filename}")

    drives = ["C:\\", "D:\\", "E:\\"]

    for drive in drives:

        if os.path.exists(drive):

            for root, dirs, files in os.walk(drive):

                for file in files:

                    if filename.lower() in file.lower():

                        path = os.path.join(root, file)

                        print("\nFOUND:", path)

                        speak("File found")

                        try:

                            os.startfile(path)

                        except:

                            pass

                        return

    speak("File not found")

def open_website(command):

    if "youtube" in command:

        webbrowser.open("https://youtube.com")

        speak("Opening YouTube")

    elif "google" in command:

        webbrowser.open("https://google.com")

        speak("Opening Google")

    elif "instagram" in command:

        webbrowser.open("https://instagram.com")

        speak("Opening Instagram")

    elif "github" in command:

        webbrowser.open("https://github.com")

        speak("Opening GitHub")

def find_and_open_app(app_name):

    speak(f"Searching for {app_name}")

    drives = ["C:\\", "D:\\", "E:\\"]

    for drive in drives:

        if os.path.exists(drive):

            for root, dirs, files in os.walk(drive):

                for file in files:

                    if (app_name.lower() in file.lower()
                        and file.endswith(".exe")):

                        app_path = os.path.join(root, file)

                        print("\nFOUND:", app_path)

                        speak(f"Opening {app_name}")

                        os.startfile(app_path)

                        return

    speak("Application not found")
    

    for location in possible_locations:

        for root, dirs, files in os.walk(location):

            for file in files:

                if app_name.lower() in file.lower() and file.endswith(".exe"):

                    app_path = os.path.join(root, file)

                    print("FOUND:", app_path)

                    speak(f"Opening {app_name}")

                    os.startfile(app_path)

                    return

    speak("Application not found")

def run_rayan():

    speak("Hello. I am RAYAN. Your personal AI assistant.")

    while True:

        command = listen()

        if command == "":
            continue
        if keyboard.is_pressed("esc"):

           speak("Shutting down")

           break

        if ("exit" in command or
            "stop" in command or
            "bye" in command):

            speak("Goodbye")

            break


        elif "time" in command:

            now = datetime.datetime.now().strftime("%I:%M %p")

            speak(f"The time is {now}")

  
        elif "open" in command:

           app_name = command.replace("open", "").strip()

           find_and_open_app(app_name) 

    

        elif "search file" in command:

            speak("Tell me the file name")

            filename = listen()

            if filename != "":

                search_file(filename)

        elif "search" in command:

            query = command.replace("search", "")

            url = f"https://www.google.com/search?q={query}"

            webbrowser.open(url)

            speak(f"Searching for {query}")

        elif ("youtube" in command or
              "google" in command or
              "instagram" in command or
              "github" in command):

            open_website(command)


        else:

            speak("I did not understand the command")

print("Microphone test starting...")
if __name__ == "__main__":

    try:

        print("RAYAN STARTING...")

        run_rayan()

    except Exception as e:

        print("CRASH ERROR:", e)

        input("Press Enter to exit...")