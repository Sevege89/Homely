from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.constants.callbacks import BACK_TO_CATEGORIES, CLEAR_CART


def get_cart_keyboard(has_items: bool) -> InlineKeyboardMarkup:
    keyboard = []

    if has_items:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="🚀 Оформить заказ",
                    callback_data="checkout",
                )
            ]
        )

    keyboard.extend(
        [
            [
                InlineKeyboardButton(
                    text="🗑 Очистить",
                    callback_data=CLEAR_CART,
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Категории",
                    callback_data=BACK_TO_CATEGORIES,
                )
            ],
        ]
    )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
