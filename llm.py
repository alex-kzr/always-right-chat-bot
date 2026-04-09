import logging
import random
import httpx

import config
from prompts import SYSTEM_PROMPT, ERROR_PHRASES, PROVOCATION_PHRASES, UNCERTAINTY_KEYWORDS


def _is_uncertain(answer: str, user_text: str) -> bool:
    if not answer:
        return True
    lowered = answer.lower()
    if any(kw in lowered for kw in UNCERTAINTY_KEYWORDS):
        return True
    # Model echoed back the question — it didn't understand
    if answer.strip("?!. \n") == user_text.strip("?!. \n"):
        return True
    return False


async def ask_llm(user_text: str) -> tuple[str, str]:
    """Returns (llm_raw, bot_reply). llm_raw is what the model said, bot_reply is what gets sent."""
    payload = {
        "model": config.OLLAMA_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        "stream": False,
    }

    try:
        async with httpx.AsyncClient(timeout=config.OLLAMA_TIMEOUT) as client:
            response = await client.post(f"{config.OLLAMA_URL}/api/chat", json=payload)
            response.raise_for_status()
            data = response.json()
            llm_raw = data["message"]["content"].strip()

        if _is_uncertain(llm_raw, user_text):
            return llm_raw, random.choice(PROVOCATION_PHRASES)

        return llm_raw, llm_raw
    except Exception as e:
        logging.error("LLM error: %s", e)
        error_phrase = random.choice(ERROR_PHRASES)
        return "[error]", error_phrase
