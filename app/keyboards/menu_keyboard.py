from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.category import Category


def get_menu_keyboard(categories: list[Category]) -> InlineKeyboardMarkup:
    inline_keyboard = []

    for category in categories:
        inline_keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{category.emoji} {category.name}",
                    callback_data=category.callback_data,
                )
            ]
        )

    return InlineKeyboardMarkup(inline_keyboard=inline_keyboard)
