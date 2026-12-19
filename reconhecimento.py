
import speech_recognition as sr

reconhecedor = sr.Recognizer()


def ouvir():
    with sr.Microphone(device_index=2) as microfone:
        print("\nJARVIS: Estou ouvindo, senhor...")

        reconhecedor.adjust_for_ambient_noise(
            microfone, duration=0.5
        )

        try:
            audio = reconhecedor.listen(
                microfone,
                timeout=5,
                phrase_time_limit=7
            )

            comando = reconhecedor.recognize_google(
                audio,
                language="pt-BR"
            )

            print(f"Você: {comando}")
            return comando.lower()

        except sr.UnknownValueError:
            print("JARVIS: Não consegui entender.")
            return ""

        except sr.RequestError:
            print("JARVIS: Erro ao conectar ao serviço de reconhecimento.")
            return ""

        except sr.WaitTimeoutError:
            return ""
