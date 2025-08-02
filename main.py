import speech_recognition as sr
import webbrowser
import pyttsx3
import requests


recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "22bcfe178ec14ce5b1bb6c53eb98fa30"



def speak(text):
    engine.say(text)
    engine.runAndWait()
    
        

# Define a simple music library with song names and URLs
class MusicLibrary:
    def __init__(self):
        self.music = {
            "shape of you": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
            "blinding lights": "https://www.youtube.com/watch?v=4NRXx6U8ABQ",
            "bad guy": "https://www.youtube.com/watch?v=DyDfgMOUjCI",
            "malang": "https://youtu.be/SxoTAvwCr4A?si=oKlciSO4mA-sgZUo",
            "stealth": "https://www.youtube.com/watch?v=U47Tr9BB_wE"
        }

musicLibrary = MusicLibrary()

def processCommand(c):
       if "open google" in c.lower():
           speak("Opening Google")
           webbrowser.open("https://www.google.com")
       elif "open youtube" in c.lower():
           speak("Opening YouTube")
           webbrowser.open("https://www.youtube.com")
       elif "open linkedin" in c.lower():
           speak("Opening LinkedIn")
           webbrowser.open("https://www.linkedin.com")
       elif c.lower().startswith("play"):
               song = c.lower().split("play ")[1]
               link = musicLibrary.music[song]
               webbrowser.open(link) 
       
       elif "news" in c.lower():
           r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
           if r.status_code == 200:
            # Parse the JSON response
            data = r.json()
            
            
            
            # Extract the articles
            articles = data.get('articles', [])
            
            # Print the headlines
            for article in articles:
                speak(article['title'])

          


if __name__ == "__main__":
    speak("Initializing Jarvis.....")
   

    while True:
        r = sr.Recognizer()
        
        print("recognizing...")
        try:   
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            
            if word.lower() == "jarvis":
                speak("Yes")
                # listen for further commands
                with sr.Microphone() as source:
                    print("jarvis active ...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processCommand(command)
                                        
        except Exception as e:
            print("Error: {0}".format(e))





