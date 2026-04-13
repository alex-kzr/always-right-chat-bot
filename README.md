# Always Right Bot

A Telegram bot with personality: answers questions through a local language model, but if it's unsure — puts you in your place instead of admitting ignorance.

---

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com/) — local server for running LLM
- Model `qwen3:0.6b`
- Telegram bot token (get from [@BotFather](https://t.me/BotFather))

---

## Installation

### 1. Clone the repository

```bash
git clone <repository url>
cd always-right-bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create `.env` file

Copy the example and fill in your data:

```bash
cp .env.example .env
```

Open `.env` and specify your bot token:

```
BOT_TOKEN=your_token_from_BotFather
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:0.6b
OLLAMA_TIMEOUT=120
```

---

## Running Ollama and loading the model

### 1. Install Ollama

Download and install from [ollama.com](https://ollama.com/download).

### 2. Start Ollama server

```bash
ollama serve
```

### 3. Load the model

```bash
ollama pull qwen3:0.6b
```

Download will take a few minutes (model size ~500 MB).

---

## Running the bot

```bash
python bot.py
```

If everything is configured correctly, you'll see a polling startup message in the terminal. The bot is ready to work.

To stop, press `Ctrl+C`.

---

## Bot commands

| Command / action | What happens |
|---|---|
| `/start` | Welcome message |
| Any text message | Bot responds via LLM |
| Photos, voice, files | Ignored |

---

## How the bot works

1. You write a message in Telegram
2. Bot sends text to local LLM (Ollama)
3. LLM generates a response
4. If the response contains signs of uncertainty — bot replaces it with a bold provocative phrase
5. Response is sent to you

Chat history is **not stored** — each message is processed independently.

---

## Troubleshooting

### Bot doesn't start: `BOT_TOKEN is not set`
Make sure the `.env` file exists and contains the line `BOT_TOKEN=...`

### Bot responds with an error phrase
Ollama is not running or not accessible. Check:
```bash
# Make sure Ollama is running
ollama serve

# Make sure the model is loaded
ollama list
```

### Bot doesn't respond to messages
Check that another instance of the bot with the same token is not running.

### Error installing dependencies
Make sure you're using Python 3.10 or later:
```bash
python --version
```
