from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import (
    ADMIN_ORDERS_BUTTON,
    ADMIN_PANEL_BUTTON,
    ADMIN_SETTINGS_BUTTON,
    ADMIN_STATS_BUTTON,
    BACK_TO_MENU_BUTTON,
)
from app.keyboards.admin import get_admin_keyboard
from app.keyboards.main_menu import main_menu
from app.services.admin_service import AdminService

router = Router()


@router.message(F.text == ADMIN_PANEL_BUTTON)
async def open_admin_panel(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к панели управления")
        return

    # Отменяем любое незавершённое добавление или редактирование.
    await state.clear()

    await message.answer(
        "👨‍🍳 Панель управления\n\nВыберите раздел:",
        reply_markup=get_admin_keyboard(),
    )


@router.message(F.text == BACK_TO_MENU_BUTTON)
async def back_to_main_menu(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()

    await message.answer(
        "Главное меню",
        reply_markup=main_menu,
    )


@router.callback_query(F.data == "admin_back_to_panel")
async def admin_back_to_panel(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()
    await state.clear()

    if callback.message:
        await callback.message.edit_text(
            "👨‍🍳 Панель управления\n\nВыберите раздел:",
        )


@router.message(F.text == ADMIN_ORDERS_BUTTON)
async def admin_orders_stub(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer("📦 Заказы скоро добавим.")


@router.message(F.text == ADMIN_STATS_BUTTON)
async def admin_stats_stub(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer("📊 Статистику скоро добавим.")


@router.message(F.text == ADMIN_SETTINGS_BUTTON)
async def admin_settings_stub(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer("⚙️ Настройки скоро добавим.")
