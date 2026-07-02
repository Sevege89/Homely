from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import (
    ADMIN_PANEL_BUTTON,
    BACK_TO_MENU_BUTTON,
)
from app.keyboards.admin import get_admin_keyboard
from app.keyboards.main_menu import main_menu
from app.services.admin_service import AdminService

router = Router()


@router.message(F.text == ADMIN_PANEL_BUTTON)
async def open_admin_panel(message: Message) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к админ-панели")
        return

    await message.answer(
        "👨‍🍳 Админ-панель\n\nВыберите действие:",
        reply_markup=get_admin_keyboard(),
    )


@router.message(F.text == BACK_TO_MENU_BUTTON)
async def back_to_main_menu(message: Message, state: FSMContext) -> None:
    await state.clear()

    await message.answer(
        "Главное меню",
        reply_markup=main_menu,
    )


@router.callback_query(F.data == "admin_back_to_panel")
async def admin_back_to_panel(callback: CallbackQuery) -> None:
    await callback.answer()

    if callback.message:
        await callback.message.edit_text(
            "👨‍🍳 Админ-панель\n\nВыберите действие:",
        )
