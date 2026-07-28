from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

from app.keyboards.user_order_keyboard import (
    get_user_order_keyboard,
)
from app.keyboards.user_orders_keyboard import (
    get_user_orders_keyboard,
)
from app.services.order_exceptions import UserNotFoundError
from app.services.order_service import OrderService
from app.utils.order_formatter import OrderFormatter

router = Router()


@router.message(F.text == "📦 Мои заказы")
async def user_orders_handler(message: Message) -> None:
    """Показывает пользователю историю его заказов."""

    if message.from_user is None:
        return

    service = OrderService()

    try:
        orders = await service.get_user_orders(
            telegram_id=message.from_user.id,
        )
    except UserNotFoundError:
        await message.answer(
            "Не удалось найти пользователя. Сначала отправьте /start."
        )
        return

    await message.answer(
        text=OrderFormatter.format_user_orders_list(orders),
        reply_markup=(
            get_user_orders_keyboard(orders)
            if orders
            else None
        ),
        parse_mode="HTML",
    )


@router.callback_query(F.data.startswith("user_order:"))
async def user_order_handler(
    callback: CallbackQuery,
) -> None:
    """Открывает карточку выбранного заказа."""

    if callback.message is None or callback.data is None:
        return

    try:
        order_id = int(callback.data.split(":", maxsplit=1)[1])
    except (IndexError, ValueError):
        await callback.answer(
            "Некорректный номер заказа.",
            show_alert=True,
        )
        return

    service = OrderService()

    try:
        order = await service.get_user_order(
            telegram_id=callback.from_user.id,
            order_id=order_id,
        )
    except UserNotFoundError:
        await callback.answer(
            "Пользователь не найден.",
            show_alert=True,
        )
        return

    if order is None:
        await callback.answer(
            "Заказ не найден.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        text=OrderFormatter.format_user_order_details(order),
        reply_markup=get_user_order_keyboard(),
        parse_mode="HTML",
    )

    await callback.answer()


@router.callback_query(F.data == "user_orders")
async def back_to_user_orders_handler(
    callback: CallbackQuery,
) -> None:
    """Возвращает пользователя к списку его заказов."""

    if callback.message is None:
        return

    service = OrderService()

    try:
        orders = await service.get_user_orders(
            telegram_id=callback.from_user.id,
        )
    except UserNotFoundError:
        await callback.answer(
            "Пользователь не найден.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        text=OrderFormatter.format_user_orders_list(orders),
        reply_markup=(
            get_user_orders_keyboard(orders)
            if orders
            else None
        ),
        parse_mode="HTML",
    )

    await callback.answer()