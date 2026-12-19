
import datetime
import webbrowser
import os

from voz import falar
from reconhecimento import ouvir

falar("Sistema iniciado. Olá, senhor!")

while True:

    comando = ouvir()

    if not comando:
        continue

    # Remove a palavra de ativação
    comando = comando.replace("jarvis", "").strip()

    if "hora" in comando:
        hora = datetime.datetime.now().strftime("%H:%M")
        falar(f"Agora são {hora}")

    elif "youtube" in comando:
        falar("Abrindo YouTube, senhor.")
        webbrowser.open("https://www.youtube.com")

    elif "google" in comando:
        falar("Abrindo Google, senhor.")
        webbrowser.open("https://www.google.com")

    elif "bloco de notas" in comando:
        falar("Abrindo Bloco de Notas.")
        os.system("notepad.exe")

    elif "epic games" in comando:
        falar("Abrindo Epic Games.")
        os.system("start com.epicgames.launcher://")

    elif "sair" in comando or "desligar" in comando:
        falar("Desligando. Até logo, senhor!")
        break

    else:
        falar("Ainda não conheço esse comando, senhor.")
