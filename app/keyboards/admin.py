from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from app.constants.buttons import (
    ADMIN_MENU_BUTTON,
    ADMIN_ORDERS_BUTTON,
    ADMIN_SETTINGS_BUTTON,
    ADMIN_STATS_BUTTON,
    BACK_TO_MENU_BUTTON,
)


def get_admin_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=ADMIN_MENU_BUTTON)],
            [KeyboardButton(text=ADMIN_ORDERS_BUTTON)],
            [KeyboardButton(text=ADMIN_STATS_BUTTON)],
            [KeyboardButton(text=ADMIN_SETTINGS_BUTTON)],
            [KeyboardButton(text=BACK_TO_MENU_BUTTON)],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите раздел...",
    )
