from aiogram import F, Router
from aiogram.types import Message

from app.constants.buttons import MENU_BUTTON
from app.constants.texts import MENU_TEXT
from app.keyboards.menu_keyboard import get_menu_keyboard
from app.services.category_service import CategoryService

router = Router()


@router.message(F.text == MENU_BUTTON)
async def menu_handler(message: Message) -> None:
    service = CategoryService()

    categories = await service.get_all()
    keyboard = get_menu_keyboard(categories)

    await message.answer(
        text=MENU_TEXT,
        reply_markup=keyboard,
        parse_mode="HTML",
    )
