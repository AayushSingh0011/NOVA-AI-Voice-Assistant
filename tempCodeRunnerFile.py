import  speech_recognition as sr
import webbrowser
# import music_library
import pyttsx3

                                           #   pip install pocketsphinx

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

if __name__ =="main ":
    speak("initializing jarvis...")
    while True:

        r=sr.recognizer()
        with sr.microphone() as source:
           print("Listening...")
           audio = r.listen(source)

           print("Recognizing...")
        try:
            command= r.recognize_google_cloud(audio)
            print(command)
        except sr.UnKnownvalueError:
            print("sphinx could understand audio")
        except sr.RequestError as e:
            print("sphinix error;{0}".format(e))


    # def processcomand(c):
    #     if "open google"in c.lower():
    #         webbrowser.open("https://google.com")
    #     elif"open youtube"in c.lower():
    #         webbrowser.open("https://youtube.com")
    #     elif c.lower().startswith("play"):
    #          song = c.lower().split(" ")[1]
    #          link = music_library.music[song]
    #          webbrowser.open(link)


  
