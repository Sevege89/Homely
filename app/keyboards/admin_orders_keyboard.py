from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.order import Order, OrderStatus
from app.utils.order_formatter import OrderFormatter


def get_admin_orders_menu_keyboard() -> InlineKeyboardMarkup:
    """Главное меню раздела заказов."""

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📦 Активные",
                    callback_data="admin_orders_active",
                )
            ],
            [
                InlineKeyboardButton(
                    text="📁 Архив",
                    callback_data="admin_orders_archive",
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data="admin_back_to_panel",
                )
            ],
        ]
    )


def get_admin_orders_keyboard(
    orders: list[Order],
) -> InlineKeyboardMarkup:
    keyboard = []

    for order in orders:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=(
                        f"{OrderFormatter.format_status(order.status)} • "
                        f"№{order.id} • "
                        f"{OrderFormatter.format_money(order.total_amount)}"
                    ),
                    callback_data=f"admin_order:{order.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="🔄 Обновить",
                callback_data="admin_orders_refresh",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Назад",
                callback_data="admin_orders_menu",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )


def get_admin_order_keyboard(
    order: Order,
) -> InlineKeyboardMarkup:
    keyboard: list[list[InlineKeyboardButton]] = []

    if order.status == OrderStatus.NEW:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="✅ Подтвердить",
                    callback_data=f"admin_order_confirm:{order.id}",
                ),
                InlineKeyboardButton(
                    text="❌ Отменить",
                    callback_data=f"admin_order_cancel:{order.id}",
                ),
            ]
        )

    elif order.status == OrderStatus.CONFIRMED:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="👨‍🍳 Начать готовить",
                    callback_data=f"admin_order_cooking:{order.id}",
                ),
            ]
        )

    elif order.status == OrderStatus.COOKING:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="🛵 Передать в доставку",
                    callback_data=f"admin_order_delivering:{order.id}",
                ),
            ]
        )

    elif order.status == OrderStatus.DELIVERING:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="✔ Завершить заказ",
                    callback_data=f"admin_order_complete:{order.id}",
                ),
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ К списку заказов",
                callback_data="admin_orders_active",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )