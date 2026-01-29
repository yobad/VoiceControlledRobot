"""
Author: Youmna Badawy
Date: 29 Jan 2026
Description:
"""
import speech_recognition as sr


# That's the object that does the recognition part
speech = sr.Recognizer()


with sr.Microphone() as source:  #Built-in way to access the computer's microphone
    audio = speech.listen(source)
    try:
        text = speech.recognize_tensorflow(audio)
        print(text)
    except Exception as e:
        print(e)

