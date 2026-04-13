# 🤖 Always Right Bot — Project Overview

## 🎯 Goal

A Telegram bot with character: answers questions through a local LLM, and if the model expresses uncertainty or doesn't understand the question — the bot provokes the user with bold phrases instead of admitting ignorance.

---

## 🧩 What the bot does

- 💬 Accepts text messages from the user in Telegram
- 🧠 Sends text to a local language model (LLM) via Ollama REST API
- 🔍 Analyzes the LLM response for signs of uncertainty
- 😤 When uncertain — replaces response with a provocative phrase from a fixed list
- 📨 Returns the final response to the user
- 🚨 On errors (LLM unavailable, etc.) — responds with a friendly phrase without technical details
- 🙋 Handles the `/start` command with a welcome message

Each message is processed **independently** — chat history is not stored.

---

## 🛠️ Tech Stack

| Component | Solution |
|-----------|---------|
| 🐍 Language | Python 3.10+ |
| 📡 Telegram API | [aiogram 3.15](https://docs.aiogram.dev/) — polling mode |
| 🧠 LLM | [Ollama](https://ollama.com/) with model `qwen3:0.6b` |
| 🌐 HTTP client | `httpx` (async) — for requests to Ollama API |
| ⚙️ Configuration | `python-dotenv` — environment variables from `.env` |

---

## 🏗️ Architecture

```
Telegram → Bot → LLM → (response analysis) → Bot → Telegram
```

The bot is built on the principle of maximum simplicity:

- ❌ No database
- ❌ No state storage or chat history
- ❌ No webhooks — polling only
- ✅ Single input stream: message → LLM → analysis → response

---

## 📁 Project Structure

```
always-right-bot/
├── bot.py              # Entry point, initialization and polling startup
├── handlers.py         # Telegram message handlers (Router)
├── llm.py              # Ollama interaction + uncertainty detector
├── prompts.py          # System prompt, provocation phrases, detection keywords
├── config.py           # Configuration from environment variables
├── .env                # Secrets (not in git)
├── .env.example        # Template for .env
├── requirements.txt    # Dependencies
├── docs/
│   ├── overview.md     # This file
│   ├── plan.md         # Task plan
│   └── process.md      # Agent instruction
└── README.md           # Running instructions
```

---

## 😤 Bot behavior

### ✅ Knows the answer
Responds to the point — with text from LLM.

### ❓ Doesn't know or is unsure
Detector in `llm.py` checks the LLM response for uncertainty marker words (`not sure`, `can't help`, `clarify`, etc.), and also for "echo response" (model returned the question unchanged). When triggered — bot returns a random provocative phrase:
- "You really don't know that? Are you messing with me!"
- "Even first graders know that. Don't waste my time."
- "Are you serious right now or joking?"
- and 7 more phrases (all in `prompts.py`)

### 💥 Error (LLM unavailable, etc.)
User gets one of 3 friendly phrases — without technical details.

---

## ⚙️ Key architectural decision: hybrid uncertainty detector

`qwen3:0.6b` is a very small model (0.6B parameters). It cannot reliably follow complex system prompt instructions about "when to use provocations". Therefore, a **hybrid approach** is implemented:

1. System prompt — short and simple, sets only communication style
2. Provocation logic — implemented in Python code (`llm.py`):
   - List of uncertainty marker keywords (`UNCERTAINTY_KEYWORDS` in `prompts.py`)
   - Echo response detector (model returned question unchanged)
   - When any detector triggers — returns random phrase from `PROVOCATION_PHRASES`

---

## 🚫 MVP Limitations

- Chat history is not supported — each request is isolated
- Only one model supported (`qwen3:0.6b`) — no switching in chat
- Logging not implemented
- Text messages only (media, voice, files — ignored)
- Small model (0.6B) prone to confident hallucinations for strange questions — uncertainty detector triggers only on explicit doubt markers in the response
