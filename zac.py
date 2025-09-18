import speech_recognition as sr
from gtts import gTTS
import playsound
import os
import webbrowser
import wikipedia
import sys
import tempfile

# Speak function
def speak(text):
    try:
        import uuid
        filename = f"temp_{uuid.uuid4().hex}.mp3"  # unique temp file
        tts = gTTS(text=text, lang='en')
        tts.save(filename)
        playsound.playsound(filename)
        os.remove(filename)  # delete after playing
    except Exception as e:
        print(f"Error in speak: {e}")


# Listen function
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("ZAC (Sir): Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            speak("Sir, I cannot connect to the speech service.")
            return ""

# Command handler
def handle_command(command):
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube, Sir.")

    elif "play" in command and "youtube" in command:
        song = command.replace("play", "").replace("on youtube", "").strip()
        if song:
            url = f"https://www.youtube.com/results?search_query={song}"
            webbrowser.open(url)
            speak(f"Searching for {song} on YouTube, Sir.")
        else:
            speak("Which song do you want me to play, Sir?")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google, Sir.")

    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            try:
                result = wikipedia.summary(query, sentences=2)
                speak(result)
            except:
                speak("Sorry Sir, I couldn't find results.")
        else:
            speak("What should I search for, Sir?")

    elif "exit" in command or "quit" in command:
        speak("Shutting down. Goodbye Sir.")
        sys.exit()

    elif any(word in command.lower() for word in ["hello", "hi", "hey"]):

        speak("Hello Sir, how can I assist you?")

    else:

    
        speak("Sorry Sir, I did not understand.")

# Main loop
if __name__ == "__main__":
    speak("Activating ZAC, at your service Sir.")
    while True:
        command = listen()           # continuously listen
        if command:
            handle_command(command)  # process immediately


# Removed duplicate main block
