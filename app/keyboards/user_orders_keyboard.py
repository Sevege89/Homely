from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.order import Order
from app.utils.order_formatter import OrderFormatter


def get_user_orders_keyboard(
    orders: list[Order],
) -> InlineKeyboardMarkup:
    """Создаёт клавиатуру со списком заказов пользователя."""

    buttons = [
        [
            InlineKeyboardButton(
                text=(
                    f"Заказ №{order.id} · "
                    f"{OrderFormatter.format_status(order.status)}"
                ),
                callback_data=f"user_order:{order.id}",
            )
        ]
        for order in orders
    ]

    return InlineKeyboardMarkup(
        inline_keyboard=buttons,
    )