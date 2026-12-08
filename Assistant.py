# Importing Modules
import pyttsx3  # For text to speeh
import speech_recognition as sr  # For Speech to text
import time  # Work to time and timeslaps

# Initialize pyttsx3
engine = pyttsx3.init("sapi5")


# Output in voice
def speak(text):
    engine.setProperty("rate", 200)
    engine.setProperty("volume", 1.0)
    engine.stop()
    print("Speaking....", text)
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.2)


# Listen to your command and send to assistant
rec = sr.Recognizer()
# Lower value: More sensitive to quieter sounds.
rec.energy_threshold = 300
rec.dynamic_energy_threshold = True


# +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# Listen your command through system's microphone
def listen():
    with sr.Microphone() as source:
        print("Say something...")
        rec.pause_threshold = 0.8  # Determines how long you must remain silent before the recognizer considers your phrase finished.
        rec.operation_timeout = (
            20  # Controls the timeout for certain recognition operations.
        )
        audio = rec.listen(source)

    try:
        text = rec.recognize_google(audio).lower()
        print("Your command:", text)
        return text

    except sr.UnknownValueError:
        print("Sorry, I couldn't understand.")
        return

    except sr.RequestError:
        print("Internet connection or recognition service error.")
        return


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
def assistant():
    print("Hello i am you personal voice assistant", end="\n")
    speak("Hello i am you personal voice assistant")
    speak("tell me what can i do for you")
    while True:
        command = listen()

        # Greet ,,,
        if command == "hello":
            speak("Welcome ! What is you name")
            name = listen()
            speak(f"How are you {name}")
        # ================================================================================================

        # Stop Assistant
        elif command == "stop" or command == "exit" or command == "ok bye":
            speak("Thank you ,Good Byee !!")
            break


assistant()
