import speech_recognition as sr
import win32com.client

import os
import webbrowser
import openai
#from config import apikey
import datetime
import random
import numpy as np

speaker = win32com.client.Dispatch("SAPI.SpVoice")

def say(text):
    speaker.Speak(text)



def takeCommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=7)
        except sr.WaitTimeoutError:
            print("Listening timed out, no speech detected")
            return None

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-IN")
        print(f"User said: {query}")
        return query.lower()

    except sr.UnknownValueError:
        print("Sorry, I could not understand")
        return None

    except sr.RequestError:
        print("Network error")
        return None


def main():
    say("Hello Sir, I am Jarvis")

    while True:
        query = takeCommand()
        sites = [["youtube", "https://www.youtube.com"], ["wikipedia", "https://www.wikipedia.com"], ["google", "https://www.google.com"],]
        for site in sites:
            if f"Open {site[0]}".lower() in query.lower():
                say(f"Opening {site[0]} sir...")
                webbrowser.open(site[1])
        if "the time" in query:
            
            hour = datetime.datetime.now().strftime("%H")
            min = datetime.datetime.now().strftime("%M")
           
            say(f"Sir time is {hour} bajke {min} minutes")

        #if "open facetime".lower() in query.lower():
            #os.system(f"Microsoft.WindowsCamera_8wekyb3d8bbwe!App")



        if query is None:
            continue

        if "exit" in query or "quit" in query:
            say("Goodbye")
            break

        say(query)


if __name__ == "__main__":
    main()
