from collections.abc import Awaitable, Callable

from aiogram import F, Router
from aiogram.enums import ParseMode
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import ADMIN_ORDERS_BUTTON
from app.keyboards.admin_orders_keyboard import (
    get_admin_orders_keyboard,
    get_admin_orders_menu_keyboard,
)
from app.models.order import Order
from app.services.admin_order_service import AdminOrderService
from app.utils.order_formatter import OrderFormatter

router = Router()


async def send_orders(
    target: Message | CallbackQuery,
    loader: Callable[..., Awaitable[list[Order]]],
    empty_text: str,
) -> None:
    """Показывает список заказов."""

    orders = await loader()

    if isinstance(target, Message):
        if not orders:
            await target.answer(empty_text)
            return

        await target.answer(
            OrderFormatter.format_orders_list(orders),
            parse_mode=ParseMode.HTML,
            reply_markup=get_admin_orders_keyboard(orders),
        )
        return

    if not target.message:
        return

    if not orders:
        await target.message.edit_text(empty_text)
        return

    await target.message.edit_text(
        OrderFormatter.format_orders_list(orders),
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_orders_keyboard(orders),
    )


@router.message(F.text == ADMIN_ORDERS_BUTTON)
async def show_orders(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()

    await message.answer(
        "📦 Заказы\n\nВыберите раздел:",
        reply_markup=get_admin_orders_menu_keyboard(),
    )


@router.callback_query(F.data == "admin_orders_menu")
async def orders_menu(
    callback: CallbackQuery,
) -> None:
    await callback.answer()

    if not callback.message:
        return

    await callback.message.edit_text(
        "📦 Заказы\n\nВыберите раздел:",
        reply_markup=get_admin_orders_menu_keyboard(),
    )


@router.callback_query(F.data == "admin_orders_active")
async def active_orders(
    callback: CallbackQuery,
) -> None:
    await callback.answer()

    service = AdminOrderService()

    await send_orders(
        callback,
        loader=service.get_active_orders,
        empty_text="📦 Активных заказов нет.",
    )


@router.callback_query(F.data == "admin_orders_archive")
async def archive_orders(
    callback: CallbackQuery,
) -> None:
    await callback.answer()

    service = AdminOrderService()

    await send_orders(
        callback,
        loader=service.get_archived_orders,
        empty_text="📁 Архив заказов пуст.",
    )


@router.callback_query(F.data == "admin_orders_refresh")
async def refresh_orders(
    callback: CallbackQuery,
) -> None:
    await callback.answer("Обновлено")

    service = AdminOrderService()

    await send_orders(
        callback,
        loader=service.get_active_orders,
        empty_text="📦 Активных заказов нет.",
    )