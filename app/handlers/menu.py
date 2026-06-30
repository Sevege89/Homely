from aiogram import F, Router
from aiogram.types import Message

from app.constants.texts import MENU_TEXT
from app.keyboards.menu_keyboard import menu_keyboard

router = Router()


@router.message(F.text == "🍔 Меню")
async def menu_handler(message: Message):
    await message.answer(
        text=MENU_TEXT,
        reply_markup=menu_keyboard,
        parse_mode="HTML",
    )
