# import speech_recognition as sr
# import webbrowser
# import pyttsx3

# # Initialize recognizer and speech engine
# recognizer = sr.Recognizer()
# engine = pyttsx3.init()

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()

# if __name__ == "__main__":
#     speak("Initializing Jarvis......")
#     while(True):
#         #Listen for the wake word "Jarvis"
#         #obtain audio from the microphone
#         r=sr.Recognizer()
#         with sr.Microphone() as source:
#             print("Listening!")
#             audio=r.listen(source)
#         try:
#             command=r.recognize_google_cloud(audio)
#             print("You said: " + command)
#         except sr.UnknownValueError:
#             print("Google Cloud Speech could not understand audio")
#         except sr.RequestError as e:
#             print("Could not request results from Google Cloud Speech service; {0}".format(e))  
#         finally:
#             if "Jarvis" in command:
#                 speak("Yes Sir, How can I help you?")
#                 if "open YouTube" in command:
#                     webbrowser.open("https://www.youtube.com")
#                 elif "open Google" in command:
#                     webbrowser.open("https://www.google.com")
#                 elif "open Facebook" in command:
#                     webbrowser.open("https://www.facebook.com")
#                 elif "open Twitter" in command:
#                     webbrowser.open("https://www.twitter.com")
#                 elif "open Instagram" in command:
#                     webbrowser.open("https://www.instagram.com")
                

       
# #recognize speech using Sphinx
#         # try:
#         #      command=r.recognize_sphinx(audio)
#         #      print(command)
#         # except sr.UnknownValueError:
#         #     print("Sphinx could not understand audio")
#         # except sr.RequestError as e:
#         #     print("Sphinx error; {0}".format(e))
# #this is unable to recognize hencre use google api 


import speech_recognition as sr
import pyttsx3
import webbrowser
import time

recognizer = sr.Recognizer()

engine = pyttsx3.init()   # ⭐ remove espeak
engine.setProperty("rate", 165)
engine.setProperty("volume", 1)

def speak(text):
    engine.stop()     # ⭐ important
    engine.say(text)
    engine.runAndWait()


# ⭐ split intro
speak("Hello. I am Jarvis.")
speak("Say Jarvis if you need help.")
speak("Say open YouTube, open Google, open Facebook.")
speak("Say exit to stop me.")

time.sleep(1)

print("Jarvis Active...")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)

        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)

        if "jarvis" in command:
            speak("Yes. How can I help you?")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "exit" in command:
            speak("Goodbye")
            break

    except sr.UnknownValueError:
        print("Not understood")

    except sr.RequestError:
        print("Network error")

print("Jarvis stopped")