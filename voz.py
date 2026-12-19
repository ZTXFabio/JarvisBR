
import pyttsx3

voz = pyttsx3.init()

voz.setProperty("rate", 190)
voz.setProperty("volume", 1.0)


def falar(texto):
    voz.say(texto)
    voz.runAndWait()
