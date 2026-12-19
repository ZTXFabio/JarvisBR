
import speech_recognition as sr

microfone = sr.Microphone(device_index=2)
reconhecedor = sr.Recognizer()

print("Microfones disponíveis:")

for indice, nome in enumerate(sr.Microphone.list_microphone_names()):
    print(indice, nome)

with microfone as source:
    print("\nFale alguma coisa...")
    reconhecedor.adjust_for_ambient_noise(source)
    audio = reconhecedor.listen(source)

print("Processando áudio...")

try:
    texto = reconhecedor.recognize_google(
        audio,
        language="pt-BR"
    )
    print("Você disse:", texto)

except Exception as erro:
    print("Erro:", erro)
