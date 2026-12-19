# J.A.R.V.I.S. — Assistente Virtual em Python

Um assistente virtual de voz feito em **Python**, com respostas faladas em português e reconhecimento de comandos pelo microfone. O projeto está em desenvolvimento e foi criado como parte dos meus estudos de programação.

## Funcionalidades atuais

- Reconhecimento de fala em português do Brasil (`pt-BR`).
- Respostas por voz usando `pyttsx3`.
- Consulta da hora atual.
- Abertura do YouTube e do Google no navegador.
- Abertura do Bloco de Notas.
- Inicialização do Epic Games Launcher.
- Encerramento por comando de voz.

## Tecnologias

- **Python**
- **SpeechRecognition** — reconhecimento de fala.
- **PyAudio** — captura de áudio pelo microfone.
- **pyttsx3** — síntese de voz.

## Como executar

O projeto foi desenvolvido e testado no Windows.

1. Instale o Python 3.13.
2. Clone o repositório:

   ```powershell
   git clone https://github.com/ZTXFabio/JarvisBR.git
   cd JarvisBR
   ```

3. Crie e ative um ambiente virtual:

   ```powershell
   py -3.13 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Instale as dependências:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Execute o assistente:

   ```powershell
   python main.py
   ```

**Observação:** o reconhecimento de fala usa o serviço Google Speech Recognition e precisa de conexão com a internet.

## Comandos disponíveis

| Comando falado | Ação |
| --- | --- |
| "Jarvis, que horas são?" | Informa a hora atual |
| "Jarvis, abrir YouTube" | Abre o YouTube |
| "Jarvis, abrir Google" | Abre o Google |
| "Jarvis, abrir bloco de notas" | Abre o Bloco de Notas |
| "Jarvis, abrir Epic Games" | Inicia o Epic Games Launcher |
| "Jarvis, sair" ou "Jarvis, desligar" | Encerra o assistente |

## Microfone

O arquivo `reconhecimento.py` está configurado para usar o microfone de índice `2` (`device_index=2`), que foi o dispositivo utilizado durante os testes. Se o seu microfone tiver outro índice, ajuste esse valor no arquivo.

O script `teste_microfone.py` pode ser usado para listar e testar os microfones disponíveis.

## Estrutura do projeto

```text
JarvisBR/
├── main.py             # Inicialização e interpretação dos comandos
├── reconhecimento.py   # Captura e reconhecimento de voz
├── voz.py              # Respostas faladas
├── teste_microfone.py  # Teste dos dispositivos de áudio
├── comandos.py         # Módulo em desenvolvimento
├── inteligência.py     # Módulo em desenvolvimento
├── requirements.txt    # Dependências do projeto
└── .gitignore
```

## Próximos passos

- Organizar os comandos em módulos.
- Melhorar a identificação da palavra de ativação.
- Adicionar novos comandos e funcionalidades.
- Tornar a configuração do microfone mais simples.

---

Desenvolvido por **ZTXFabio** como projeto de aprendizado em Python.
