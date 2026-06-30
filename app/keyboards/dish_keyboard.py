from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.constants.callbacks import (
    ADD_DISH,
    BACK_TO_CATEGORIES,
    OPEN_CART,
    REMOVE_DISH,
)
from app.models.dish import Dish


def get_dish_keyboard(
    dish: Dish,
    index: int,
    total: int,
    quantity: int = 0,
    cart_quantity: int = 0,
    cart_total_price: int = 0,
) -> InlineKeyboardMarkup:
    keyboard = []

    if quantity == 0:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="➕ Добавить",
                    callback_data=f"{ADD_DISH}:{dish.id}:{dish.category_id}:{index}",
                )
            ]
        )
    else:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="➖",
                    callback_data=f"{REMOVE_DISH}:{dish.id}:{dish.category_id}:{index}",
                ),
                InlineKeyboardButton(
                    text=f"{quantity} шт",
                    callback_data="ignore",
                ),
                InlineKeyboardButton(
                    text="➕",
                    callback_data=f"{ADD_DISH}:{dish.id}:{dish.category_id}:{index}",
                ),
            ]
        )

    navigation = []

    if index > 0:
        navigation.append(
            InlineKeyboardButton(
                text="◀️",
                callback_data=f"prev:{dish.category_id}:{index}",
            )
        )

    if index < total - 1:
        navigation.append(
            InlineKeyboardButton(
                text="▶️",
                callback_data=f"next:{dish.category_id}:{index}",
            )
        )

    if navigation:
        keyboard.append(navigation)

    if cart_quantity > 0:
        formatted_total = f"{cart_total_price:,}".replace(",", " ")
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"🛒 Оформить • {cart_quantity} шт • {formatted_total} ₫",
                    callback_data=OPEN_CART,
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Категории",
                callback_data=BACK_TO_CATEGORIES,
            )
        ]
    )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
