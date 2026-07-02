from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import Message

from app.constants.buttons import MENU_BUTTON
from app.constants.texts import MENU_TEXT
from app.keyboards.menu_keyboard import get_menu_keyboard
from app.services.category_service import CategoryService
from app.states.active_menu import (
    get_active_menu_message_id,
    get_user_lock,
    set_active_menu_message_id,
)

router = Router()


@router.message(F.text == MENU_BUTTON)
async def menu_handler(message: Message) -> None:
    if not message.from_user:
        return

    user_id = message.from_user.id
    lock = get_user_lock(user_id)

    async with lock:
        old_message_id = get_active_menu_message_id(user_id)

        try:
            await message.delete()
        except TelegramBadRequest:
            pass

        if old_message_id is not None:
            try:
                await message.bot.delete_message(
                    chat_id=message.chat.id,
                    message_id=old_message_id,
                )
            except TelegramBadRequest:
                pass

        service = CategoryService()
        categories = await service.get_all()

        sent_message = await message.answer(
            text=MENU_TEXT,
            reply_markup=get_menu_keyboard(categories),
            parse_mode="HTML",
        )

        set_active_menu_message_id(
            user_id=user_id,
            message_id=sent_message.message_id,
        )
