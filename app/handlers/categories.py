from aiogram import F, Router
from aiogram.types import CallbackQuery

from app.constants.texts import BURGERS_TEXT

router = Router()


@router.callback_query(F.data == "category_burgers")
async def burgers_handler(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text(
        text=BURGERS_TEXT,
        parse_mode="HTML",
    )
