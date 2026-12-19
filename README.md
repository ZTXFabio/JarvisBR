# JARVIS (Python)

Assistente interativo em português desenvolvido em Python, com suporte a **modo texto** e **modo de voz** (`--voz`), avaliação segura de expressões matemáticas via `ast`, anotações locais, abertura de sites e programas, pesquisa no Google e envio de avisos pelo **Telegram**.

---

## Funcionalidades

- **Modos de interação:** funciona no terminal por texto ou por voz usando microfone (`SpeechRecognition` + Google Speech Recognition em `pt-BR`) e resposta falada (`pyttsx3`).
- **Hora e data:** responde à hora atual (`HH:MM`) e à data de hoje (`DD/MM/AAAA`).
- **Calculadora segura:** avalia expressões aritméticas (`+`, `-`, `*`, `/`, `//`, `%`, `**`, sinais unários e vírgulas convertidas para ponto) usando árvore sintática (`ast`), sem executar código Python arbitrário e com limites de expoente (`-100` a `100`) e magnitude.
- **Anotações persistentes:** salva notas em `dados/anotacoes.txt` (criando a pasta automaticamente) e lê as anotações registradas.
- **Pesquisa na web:** abre buscas no Google no navegador padrão.
- **Abrir sites e aplicativos:**
  - **Sites:** Google, YouTube, Gmail, Mapas / Google Maps e Wikipedia (`pt.wikipedia.org`).
  - **Aplicativos (`subprocess.Popen`):** calculadora (`calc.exe`) e bloco de notas / notepad (`notepad.exe`).
- **Avisos no Telegram:** envia notificação para um chat privado configurado via variáveis de ambiente e inclui utilitário para descobrir o `chat_id` (`--descobrir-chat-id`).

---

## Requisitos e Instalação

1. Tenha o **Python 3** instalado (o código utiliza `from __future__ import annotations` e anotações com `|`).
2. Para o **modo texto** e recursos básicos (hora, data, calculadora, anotações, navegador, programas e Telegram), apenas a biblioteca padrão do Python já é suficiente.
3. Para o **modo de voz** (`--voz`), instale as dependências de voz no seu ambiente (o próprio código sugere `py -m pip install -r requirements.txt`):

```bash
py -m pip install -r requirements.txt

Observação: A classe VoiceIO importa pyttsx3 e speech_recognition apenas quando --voz é utilizado. Em sistemas operacionais diferentes do Windows, o mapeamento de executáveis em _open_target (calc.exe e notepad.exe) pode exigir ajuste conforme o ambiente.
Como Usar
1. Modo texto (padrão)
py jarvis.py
2. Modo de voz
py jarvis.py --voz
Comandos Suportados

A comparação ignora acentos e diferenças de maiúsculas/minúsculas:

Intenção	Exemplos de entrada
Ajuda	ajuda, comandos, o que voce pode fazer, menu
Hora	que horas, hora agora, me diga a hora
Data	que dia, qual a data, data de hoje, hoje e que dia
Calcular	calcule 12 * 8, calcular (10 + 5) / 3, quanto é 2,5 ** 3
Anotar	anote comprar café, anotar reunião às 15h, lembre de enviar relatório, lembre-me de...
Ler anotações	mostrar anotacoes, mostrar notas, minhas anotacoes, minhas notas, ler anotacoes, ler minhas notas
Pesquisar	pesquise receita de pão, pesquisar python ast, busque..., procure...
Abrir	abrir youtube, abra google, abre gmail, abrir mapas / google maps, abrir wikipedia, abrir calculadora, abrir bloco de notas / notepad
Aviso no Telegram	me avise, avise meu celular, me avise no telegram, mande notificacao para o celular, mande um aviso no telegram, notifique meu celular
Agradecimento	obrigado, obrigada, valeu
Sair	sair, encerrar, tchau, desligar jarvis, fechar (ou Ctrl+C / EOF)
Configuração do Telegram

Para receber o aviso no Telegram, configure as variáveis de ambiente TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID.

Passo 1: Defina o token do bot

PowerShell:

$env:TELEGRAM_BOT_TOKEN = "SEU_BOT_TOKEN"
Passo 2: Descubra seu chat_id privado

Abra o bot no Telegram, envie /start e execute:

py jarvis.py --descobrir-chat-id

O comando exibirá os chats privados encontrados e o comando para definir $env:TELEGRAM_CHAT_ID no PowerShell.

Passo 3: Defina o ID do chat

PowerShell:

$env:TELEGRAM_CHAT_ID = "ID_DO_CHAT"
Estrutura de Arquivos Gerados
dados/anotacoes.txt: arquivo criado automaticamente na mesma pasta do script quando você salva uma anotação (- texto da nota).
<ElicitationsGroup message="Quer evoluir o projeto ou o README a partir daqui?">
  <Elicitation label="Gerar um requirements.txt para o modo de voz" query="Crie um arquivo requirements.txt adequado para esse código do JARVIS em Python com pyttsx3 e SpeechRecognition."/>
  <Elicitation label="Adicionar detecção de movimento com OpenCV" query="Mostre como integrar detecção simples de movimento com OpenCV (cv2) nesse código do JARVIS em Python."/>
  <Elicitation label="Dividir o script em módulos organizados" query="Organize esse código do JARVIS em múltiplos arquivos Python (voz, comandos, telegram e utilitários) mantendo as mesmas funcionalidades."/>
</ElicitationsGroup>
