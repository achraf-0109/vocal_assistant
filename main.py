# arduino packages
from ard import led, servo, clock
from temp import temp_humid

# voice <-> text packages
from tts import speak
import speech_recognition as sr

# time package
from time import sleep

# voice to text
def takeCmd():
    r = sr.Recognizer()
    with sr.Microphone() as src:
        print("speak--------")
        audio = r.listen(src)
        # print(audio)
        try:
            print("recognize--------")
            cmd = r.recognize_google(audio, language="en")
        except Exception as e:
            return "Not Heard"

        return cmd

# take voice commands
while True:
    speak("what's your command?")
    sleep(0.5)
    cmd = takeCmd().lower()

    # read temperature and humidity
    temp = temp_humid()[0]
    humid = temp_humid()[1]

    # move servo
    if 'servo' in cmd:
        if 'on' in cmd:
            servo(181)
            speak("door is open!")
        else:
            servo(1)
            speak("door is closed!")

    # light up led
    elif 'light' in cmd:
        if 'on' in cmd:
            led(1)
            speak("light is on!")

        else:
            led(0)
            speak("light is off!")
    
    elif 'clock' in cmd:
        speak(clock())
        sleep(1)
    
    # read temperature
    elif 'temperature' in cmd:
        speak("temperature is "+ str(temp)+" celisius")
        sleep(1)
    
    # read humidity
    elif "humidity" in cmd:
        speak("humidity is "+str(humid)+" percent")
        sleep(1)

    else:
        speak("catch you later!")
        sleep(1)
        break
    
    sleep(2)