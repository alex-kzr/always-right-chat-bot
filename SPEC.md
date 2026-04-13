# Telegram Bot with Local LLM

## 🎯 Goal
Develop a Telegram bot that works as a simple AI chat using a local language model (LLM).

---

## 🧠 Task Description
Need to create a Telegram bot that:

- accepts text messages from user
- passes them to local LLM
- returns generated response back to Telegram

❗ **Important:**  
Each message must be processed independently, without storing chat history.

---

## ⚙️ MVP Technical Requirements
### 🛠️ Non-functional Requirements

#### 1. LLM
Must use local Ollama LLM with model `qwen3:0.6b`

#### 2. Programming Language
- Python
- aiogram for Telegram API interaction
- no other libraries except standard and necessary for Telegram and LLM work

#### 3. Telegram API
Use Telegram Bot API through:
- polling
- NO webhooks

#### 4. Architecture
- simplicity and clean architecture:
```Telegram → Bot → LLM → Bot → Telegram```
- No database and no state storage - bot doesn't store chat history.

#### 5. Code Writing Requirements
- Code should be generated in parts, not written completely
- As tasks are completed, code should be improved and fixed, not regenerated

---

### 📦 Functional Requirements
1. Bot must respond to any text messages:
   - receive message from Telegram
   - Send text to local LLM
   - Get response
   - Return response to user

2. Bot must correctly handle errors (e.g., if LLM unavailable or error during generation), not crash or hang. Inform user about error, but not with technical info, with a witty phrase.

3. Bot should work stably with multiple requests in a row

4. If bot knows the answer, it answers

5. If bot doesn't know or is unsure about the answer, it provokes with phrases like:
   - "You really don't know that? Are you messing with me!"
   - "Even first graders know that. Don't waste my time."
   - "Listen, if you don't know that, we have nothing to talk about."
   - "Let's not waste time on such simple questions, figure out the basics first."
   - "What nonsense. Looks like we're on different levels — no point in continuing."
   - "I'm not ready to explain such basic things from scratch."
   - "Are you serious right now or joking?"
   - "This is not the level of discussion I was expecting."
   - "No, I pass, count me out."
   - and similar

6. Handle `/start` command which will send welcome message

7. Create separate module for setting up system prompt

---

## 📤 Result

1. Check bot functionality
2. Prepare documentation that should be clear for student understanding:
   - correct brief description (`overview.md`) based on development results: what stack and architecture were used, how solution works, what limitations and bonus features (if implemented) exist
   - Prepare bot running instructions (`README.md`): what tools and LLM to use, commands and more

---

## ⭐ Functionality for Future Roadmap
- Model selection via command
- Request logging



