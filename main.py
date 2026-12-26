
import os
import pyttsx3
import speech_recognition as sr
import webbrowser
import pywhatkit

# initialize text-to-speech, this is what makes cosmic speak
engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()

# initalize recognizer
recognizer = sr.Recognizer()

# convert voice to text
def listen():
    with sr. Microphone() as source:
        speak("istening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)


        try:
            print("recognizing...")
            command = recognizer.recognize_google(audio)
            print("you said: ",command)
            return command.lower()
        except sr.UnknownValueError:
            speak(" could not understand")
            return""
        except sr.RequestError:
            speak("API error")
            return ""


# func to open files on my desktop
def open_file(file_name):
    desktop_path = os.path.join(os.path.expanduser("~"),"Desktop")

    for root,dirs,files in os.walk(desktop_path):
        for file in files:
            if file_name.lower() in file.lower():
                file_path = os.path.join(root,file)
                speak(f"Opening{file}")
                os.startfile(file_path)
                return

    speak("file not found")

# main function
def cosmic():
    speak("Hey Isha")

    while True:
        command = listen()

        if command == "":
            continue

        print("Command:", command)
        speak(f"You said {command}")

        # EXIT
        if "stop" in command or "exit" in command:
            speak("Goodbye Isha")
            break

        # GREETING
        elif "hello" in command or "hi" in command:
            speak("Hey Isha, how can I help you?")

        # OPEN GOOGLE
        elif "google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        # OPEN YOUTUBE
        elif "youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        # OPEN CHATGPT
        elif "chat gpt" in command or "chatgpt" in command:
            speak("Opening ChatGPT")
            webbrowser.open("https://chat.openai.com")

        # OPEN TAKE YOU FORWARD (Striver)
        elif "take you forward" in command or "striver" in command:
            speak("Opening Take You Forward")
            webbrowser.open("https://takeuforward.org/")

        # OPEN FILE
        elif "open file" in command:
            speak("Which file should I open?")
            file_name = listen()
            open_file(file_name)

        # PLAY YOUTUBE VIDEO
        elif "play" in command:
            video = command.replace("play", "").strip()

            if video == "":
                speak("What should I play?")
                video = listen()

            speak(f"Playing {video}")
            pywhatkit.playonyt(video)

        # SEARCH GOOGLE
        elif "search" in command:
            query = command.replace("search", "").strip()

            if query == "":
                speak("What should I search?")
                query = listen()

            speak(f"Searching {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")

        # DEFAULT RESPONSE
        else:
            speak("I did not understand the command")

# run assistant
if __name__=="__main__":
    cosmic()
    
