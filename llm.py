import random
import httpx

from config import OLLAMA_URL, OLLAMA_MODEL
from prompts import SYSTEM_PROMPT, ERROR_PHRASES, PROVOCATION_PHRASES, UNCERTAINTY_KEYWORDS


def _is_uncertain(answer: str, user_text: str) -> bool:
    lowered = answer.lower()
    if any(kw in lowered for kw in UNCERTAINTY_KEYWORDS):
        return True
    # Model echoed back the question — it didn't understand
    if answer.strip("?!. \n") == user_text.strip("?!. \n"):
        return True
    return False


async def ask_llm(user_text: str) -> str:
    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        "stream": False,
    }

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(f"{OLLAMA_URL}/api/chat", json=payload)
            response.raise_for_status()
            data = response.json()
            answer = data["message"]["content"].strip()

        if _is_uncertain(answer, user_text):
            return random.choice(PROVOCATION_PHRASES)

        return answer
    except Exception:
        return random.choice(ERROR_PHRASES)
