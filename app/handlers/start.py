from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.constants.texts import WELCOME_TEXT
from app.keyboards.main_menu import main_menu

router = Router()


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(
        text=WELCOME_TEXT,
        reply_markup=main_menu,
    )
