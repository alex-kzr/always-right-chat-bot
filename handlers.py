import logging

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from llm import ask_llm

router = Router()

WELCOME_MESSAGE = (
    "Привет. Я всегда прав — это не обсуждается.\n\n"
    "Задавай вопросы. Если ответ существует — ты его получишь. "
    "Если нет — сам виноват, что спросил."
)


@router.message(Command("start"))
async def handle_start(message: Message) -> None:
    await message.answer(WELCOME_MESSAGE)


@router.message(F.text)
async def handle_text(message: Message) -> None:
    logging.info(">>> %s: %s", message.from_user.username or message.from_user.id, message.text)
    reply = await ask_llm(message.text)
    logging.info("<<< %s", reply)
    await message.answer(reply)
