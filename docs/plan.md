# 📋 Task Plan — Always Right Bot

Statuses: `ToDo` | `InProgress` | `Done`

---

## Tasks

### TASK-01 — Project Initialization

**Description:**
Create project structure: folders, empty module files, `requirements.txt`, `.env.example`, `.gitignore`.

Files to create:
- `bot.py`
- `handlers.py`
- `llm.py`
- `prompts.py`
- `config.py`
- `requirements.txt`
- `.env.example`
- `.gitignore`

**Definition of Done:**
- All files created with correct names
- `requirements.txt` contains `aiogram` and `httpx` (or `requests`) for working with Ollama
- `.env.example` contains variables: `BOT_TOKEN`, `OLLAMA_URL`, `OLLAMA_MODEL`
- `.gitignore` excludes `.env` and `__pycache__`

**Result:** Project skeleton ready for development.

**Status:** `Done`

---

### TASK-02 — Configuration (`config.py`)

**Description:**
Implement configuration module that reads settings from environment variables (via `.env` file).

Variables:
- `BOT_TOKEN` — Telegram bot token
- `OLLAMA_URL` — Ollama address (default `http://localhost:11434`)
- `OLLAMA_MODEL` — model name (default `qwen3:0.6b`)

Use `os.getenv` or `python-dotenv` (if it doesn't complicate the stack).

**Definition of Done:**
- `config.py` exports `BOT_TOKEN`, `OLLAMA_URL`, `OLLAMA_MODEL`
- When `BOT_TOKEN` is missing — raises meaningful exception
- Default values for optional variables are set

**Result:** Centralized configuration that doesn't hardcode secrets.

**Status:** `Done`

---

### TASK-03 — System Prompt and Provocation Phrases (`prompts.py`)

**Description:**
Create `prompts.py` module with:
1. System prompt that sets the bot's character: self-confident, bold, "always right". If bot doesn't know the answer or is unsure — it should use one of the provocation phrases, not admit ignorance.
2. List of provocation phrases (at least 8 from SPEC.md and similar).
3. List of error phrases (at least 3).

Prompt should explicitly instruct LLM:
- Answer to the point if you know
- If unsure — choose one of the provocative phrases and respond with it

**Definition of Done:**
- Module contains `SYSTEM_PROMPT: str`
- Module contains `PROVOCATION_PHRASES: list[str]` (≥ 8 phrases)
- Module contains `ERROR_PHRASES: list[str]` (≥ 3 phrases)
- Prompt correctly embeds the list of provocations into the instruction

**Result:** Ready prompt module that defines bot's personality.

**Status:** `Done`

---

### TASK-04 — LLM Client (`llm.py`)

**Description:**
Implement `llm.py` module with function `ask_llm(user_text: str) -> str` that:
1. Forms request to Ollama REST API (`/api/chat` or `/api/generate`)
2. Passes system prompt from `prompts.py` and user text
3. Returns text response from model
4. On any error (timeout, unavailability, API error) — returns random phrase from `ERROR_PHRASES`

Use synchronous or async HTTP client compatible with aiogram event loop.

**Definition of Done:**
- Function `ask_llm` accepts string, returns string
- On success returns LLM response
- On error — returns one of phrases from `ERROR_PHRASES` (not exception)
- Doesn't store state between calls

**Result:** Working isolated LLM client with error handling.

**Status:** `Done`

---

### TASK-05 — Telegram Handlers (`handlers.py`)

**Description:**
Implement Telegram message handlers in `handlers.py`:

1. `/start` — sends welcome message explaining the bot "always right"
2. Any text message — passes text to `ask_llm`, returns response to user

Handlers should be registered via `Router` from aiogram.

**Definition of Done:**
- `/start` responds with welcome message in bot's character style
- Text messages correctly proxied through `ask_llm`
- Response sent back to the same user
- Non-text messages (photos, voice, etc.) — ignored or receive neutral response

**Result:** Fully working handlers for all supported events.

**Status:** `Done`

---

### TASK-06 — Entry Point (`bot.py`)

**Description:**
Implement `bot.py` — application entry point:
1. Initialize `Bot` and `Dispatcher` from aiogram
2. Connect router from `handlers.py`
3. Start polling

**Definition of Done:**
- `python bot.py` starts bot without errors
- Polling works, bot receives and processes messages
- On `Ctrl+C` bot correctly shuts down

**Result:** Runnable application.

**Status:** `Done`

---

### TASK-07 — Manual Testing

**Description:**
Check bot functionality manually:
1. Start Ollama with model `qwen3:0.6b`
2. Start bot
3. Send `/start` command — check greeting
4. Send several questions that model knows the answer to — check adequate responses
5. Send deliberately strange/meaningless question — check provocative reaction
6. Stop Ollama, send message — check error handling (user gets phrase, bot doesn't crash)
7. Send several requests in a row — check stability

**Definition of Done:**
- All 7 scenarios passed without hangs and unexpected crashes
- Responses match expected behavior from SPEC.md
- Any bugs detected and fixed (or described as separate tasks)

**Result:** Confirmed MVP functionality.

**Status:** `Done`

---

### TASK-08 — Prepare `README.md`

**Description:**
Write `README.md` with running instructions understandable to a student:

Sections:
- Brief bot description (1-2 sentences)
- Requirements: Python version, Ollama, model `qwen3:0.6b`
- Installation: cloning, creating `.env`, installing dependencies
- Running Ollama and loading model (`ollama pull qwen3:0.6b`)
- Running bot (`python bot.py`)
- Bot command description (`/start` and regular messages)
- Troubleshooting and solutions

**Definition of Done:**
- `README.md` created in project root
- Instructions reproducible "from scratch" without additional explanations
- Written in simple language understandable to a student

**Result:** Ready user documentation.

**Status:** `Done`

---

### TASK-09 — Update `docs/overview.md`

**Description:**
Update `docs/overview.md` after development:
- Clarify actual stack (library versions if important)
- Describe real file structure (if different from planned)
- Add section on limitations discovered during development
- Describe bonus solutions or deviations from SPEC if any

**Definition of Done:**
- `overview.md` reflects real project state, not project plan
- All sections are current and don't contain outdated information
- File structure in document matches real structure

**Result:** Current technical documentation of project.

**Status:** `Done`

---

### TASK-10 — Model Selection on Startup (`bot.py`, `llm.py`)

**Description:**
Add interactive LLM model selection on bot startup:
1. On startup ask Ollama for list of available models (`GET /api/tags`)
2. Output numbered list to console, marking default model from `.env`
3. Let user enter number or press Enter for default model
4. Update `config.OLLAMA_MODEL` with selected value before polling startup
5. If Ollama unavailable — continue with model from `.env`, print warning

Also fix `llm.py`: instead of `from config import OLLAMA_MODEL` use `import config` and access `config.OLLAMA_MODEL` directly — to pick up model change at runtime.

**Definition of Done:**
- On startup console shows list of available models
- User can select model by number or skip (Enter)
- Selected model used for all subsequent LLM requests
- Bot starts without errors when Ollama unavailable, uses default from `.env`
- `llm.py` reads `config.OLLAMA_MODEL` at time of each request, not at import

**Result:** Can select model without editing `.env` each time.

**Status:** `Done`

---

### TASK-11 — Increase LLM Request Timeout

**Description:**
Move HTTP request timeout to Ollama into `config.py` as variable `OLLAMA_TIMEOUT` with ability to override via `.env`. Increase default value to 120 seconds — large models (e.g., `gemma4:26b`) may generate response longer than current 60 seconds. Update `.env.example` with new variable.

**Definition of Done:**
- `config.py` exports `OLLAMA_TIMEOUT: int` (default 120)
- `llm.py` uses `config.OLLAMA_TIMEOUT` instead of hardcoded `60.0`
- `.env.example` contains `OLLAMA_TIMEOUT=120`

**Result:** Timeout configurable via `.env`, default increased to 120 sec.

**Status:** `Done`

---

### TASK-12 — Typing Indicator in Telegram

**Description:**
While bot waits for LLM response, send `typing` action to chat — user will see "bot is typing..." animation instead of silence.

Since generation can take more than 5 seconds (limit of one `send_chat_action`), need to send action in loop in parallel with LLM request: start background task (`asyncio.create_task`) that repeats `send_chat_action` every 4 seconds, and cancel it after getting response.

**Definition of Done:**
- While LLM generates response, Telegram shows "typing" indicator
- Indicator stops immediately after getting response
- On LLM error indicator also stops correctly

**Result:** User sees bot is working, not frozen.

**Status:** `Done`
