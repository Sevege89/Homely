from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.category import Category


def get_admin_category_keyboard(
    categories: list[Category],
) -> InlineKeyboardMarkup:
    keyboard = []

    for category in categories:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{category.emoji} {category.name}",
                    callback_data=f"admin_select_category:{category.id}",
                )
            ]
        )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
