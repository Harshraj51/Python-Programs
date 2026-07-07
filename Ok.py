import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import time
import subprocess
from ecapture import ecapture as ec
import json
import requests
import openai
import threading
openai.api_key = os.getenv("OPENAI_API_KEY")
model_engine='gpt-3.5-turbo'
engine=pyttsx3.init('sapi5')
voices=engine.getProperty('voices')
engine.setProperty('voice','voices[0].id')

def speak(text):
    engine.say(text)
    engine.runAndWait()
def synchronized_speak_and_print(text):
    print(text)
    speak(text)
def wishMe():
    hour=datetime.datetime.now().hour
    if hour>=0 and hour<12:
        synchronized_speak_and_print("Hello,Good Morning")
    elif hour>=12 and hour<18:
        synchronized_speak_and_print("Hello,Good Afternoon")
    else:
        synchronized_speak_and_print("Hello,Good Evening")

def takeCommand():
    
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio=r.listen(source)

        try:
            statement=r.recognize_google(audio,language='en-in')
            print(f"user said:{statement}\n")

        except Exception as e:
            speak("Pardon me, please say that again")
            return "None"
        return statement
synchronized_speak_and_print("Loading your AI personal assistant Ramu Kaka")
wishMe()
if __name__=='__main__':


    while True:
        speak("Tell me how can I help you now?")
        statement = takeCommand()
        if "good bye" in statement or "ok bye" in statement or "stop" or "bye" in statement:
            speak('your personal assistant Ramu Kaka is shutting down,Good bye')
            print('your personal assistant Ramu KaKa is shutting down,Good bye')
            break
        elif statement==0:
            continue
        prompt=statement
        completion = openai.ChatCompletion.create(model=model_engine,messages=[{"role": "system", "content": "You are a helpful assistant."},{"role": "user", "content": statement}],max_tokens=1024,temperature=0.5)
        response=completion.choices[0].message['content']
        print(response)
        speak(response)
        
