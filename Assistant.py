# Importing Modules
import pyttsx3  # For text to speeh
import speech_recognition as sr  # For Speech to text
import time  # Work to time and timeslaps
import datetime  # Working with date and time both
import webbrowser as w  # Working with browser
import os  # Working with operating system

# Register chrome browser
w.register(
    "chrome",
    None,
    w.BackgroundBrowser("C:\Program Files\Google\Chrome\Application\chrome.exe"),
)
# Set chrome browser for browsing
browse = w.get("chrome")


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
        # Date and time,,,
        elif command == "what is the current time":
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The current time is {current_time}")
        elif command == "what is today's date":
            today = datetime.datetime.now().strftime("%d-%m-%Y")
            speak(f"Today is {today}")
        # ================================================================================================
        # Online browsing,,,
        elif command == "open youtube":
            speak("Opening YouTube")
            browse.open("https://www.youtube.com/")
            speak("What would you like to search")
        elif command == "open google":
            browse.open("https://www.google.com/")
        elif command == "open google collab":
            browse.open(
                "https://colab.research.google.com/drive/1peehkpJJInbJ6xWZdymjghx7TsOKn17A"
            )
        elif command == "open my leetcode":
            speak("Opening leetcode.")
            browse.open("https://leetcode.com/u/Vyom_Pratap_Singh/")
        # =============================================================================================================
        # Creating a new file
        elif command == "create a file":
            speak("Tell me the file name with extension")
            file_name = listen()
            with open(file_name, "a") as f:
                speak("File created succesfully")
                if file_name.endswith(".txt"):  # Adding data to new file
                    while True:
                        speak("Would! you like to add something, Say yes or no")
                        answer = listen()
                        if answer == "yes":
                            speak("Speak your content")
                            data = listen()
                            f.write(data)
                        elif answer == "nope":
                            speak("Okay Thanks")
                            break
        elif command == "delete a file":
            speak("Tell me the file name with extension you want to delete?")
            file_name = listen()
            try:
                os.remove(file_name)
                speak("Deletion succesfull")
            except:
                speak("Cannot find the file or something went wrong!!")
        elif command == "create a folder":
            speak("Tell me the Name of the folder")
            folder_name = listen()
            os.mkdir(folder_name)

        # =========================================================================================================

        # Stop Assistant
        elif command == "stop" or command == "exit" or command == "ok bye":
            speak("Thank you ,Good Byee !!")
            break


assistant()
