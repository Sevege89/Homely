from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.category import Category


def get_dish_category_keyboard(
    categories: list[Category],
    dish_id: int,
    current_category_id: int,
) -> InlineKeyboardMarkup:
    keyboard = []

    for category in categories:
        category_title = f"{category.emoji} {category.name}".strip()

        if category.id == current_category_id:
            button_text = f"✅ {category_title}"
        else:
            button_text = category_title

        keyboard.append(
            [
                InlineKeyboardButton(
                    text=button_text,
                    callback_data=(
                        f"admin_set_dish_category:"
                        f"{dish_id}:"
                        f"{current_category_id}:"
                        f"{category.id}"
                    ),
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Назад",
                callback_data=(
                    f"admin_cancel_edit_dish:{dish_id}:{current_category_id}"
                ),
            )
        ]
    )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
