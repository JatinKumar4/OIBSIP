import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit

# Initialize the speech engine (text to speech)
engine = pyttsx3.init()

def talk(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    listener = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            print(f"You said: {command}")
            return command
    except:
        return ""

def run_assistant():
    command = take_command()

    if 'hello' in command:
        talk("Hello! How can I help you?")
    
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"Current time is {time}")
    
    elif 'date' in command:
        date = datetime.datetime.now().strftime('%A, %B %d, %Y')
        talk(f"Today's date is {date}")
    
    elif 'search' in command:
        search_term = command.replace('search', '')
        talk(f"Searching for {search_term}")
        pywhatkit.search(search_term)
    
    elif 'stop' in command or 'exit' in command:
        talk("Goodbye!")
        exit()
    
    else:
        talk("Sorry, I didn't understand. Please say that again.")

# Run assistant continuously
while True:
    run_assistant()
