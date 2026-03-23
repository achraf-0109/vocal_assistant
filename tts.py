from gtts import gTTS
import pygame
import os
import random
import time

def speak(text):
    # initialize counter
    i = random.random()

    # convert to audio
    speech = gTTS(text=text, lang="en", slow=False)

    # save audio
    audio_name = str(i)+'.mp3'
    speech.save(audio_name)

    # play audio from pygame
    ## start mixer
    pygame.init()
    pygame.mixer.init()

    ## load audio to mixer
    pygame.mixer.music.load(audio_name)

    ## play mixer
    pygame.mixer.music.play()

    # # 5. Keep the script alive until sound finishes
    # while pygame.mixer.music.get_busy():
    #     time.sleep(0.001)

speak("hi from ashraf who says work!")
time.sleep(0.001)
