from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from app.constants.buttons import (
    ADD_DISH_BUTTON,
    ADMIN_CATEGORIES_BUTTON,
    BACK_TO_MENU_BUTTON,
    DISH_LIST_BUTTON,
)


def get_admin_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=ADD_DISH_BUTTON)],
            [KeyboardButton(text=DISH_LIST_BUTTON)],
            [KeyboardButton(text=ADMIN_CATEGORIES_BUTTON)],
            [KeyboardButton(text=BACK_TO_MENU_BUTTON)],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие...",
    )
