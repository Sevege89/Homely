from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.constants.texts import (
    OPEN_HOMELY_TEXT,
    WELCOME_TEXT,
)
from app.keyboards.main_menu import main_menu
from app.keyboards.web_app import web_app_keyboard
from app.services.user_service import UserService


router = Router()

user_service = UserService()


@router.message(CommandStart())
async def start_command(message: Message) -> None:
    if message.from_user is None:
        return

    await user_service.create_or_update(
        telegram_user=message.from_user,
    )

    await message.answer(
        text=WELCOME_TEXT,
        reply_markup=main_menu,
    )

    await message.answer(
        text=OPEN_HOMELY_TEXT,
        reply_markup=web_app_keyboard,
    )