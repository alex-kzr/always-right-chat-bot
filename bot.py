import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN, OLLAMA_MODEL, OLLAMA_URL
from handlers import router

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    info = await bot.get_me()
    logging.info("Bot started: @%s | LLM: %s @ %s", info.username, OLLAMA_MODEL, OLLAMA_URL)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
