from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.constants.callbacks import BACK_TO_CATEGORIES, CLEAR_CART


def get_cart_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🚀 Оформить заказ",
                    callback_data="checkout",
                )
            ],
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
