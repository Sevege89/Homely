from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_user_order_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура карточки заказа."""

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⬅ К списку заказов",
                    callback_data="user_orders",
                )
            ]
        ]
    )