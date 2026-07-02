from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.category import Category


def get_admin_categories_keyboard(
    categories: list[Category],
) -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton(
                text="➕ Добавить категорию",
                callback_data="admin_add_category",
            )
        ]
    ]

    for category in categories:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"❌ {category.emoji} {category.name}",
                    callback_data=f"admin_delete_category:{category.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Назад",
                callback_data="admin_back_to_panel",
            )
        ]
    )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_confirm_delete_category_keyboard(
    category_id: int,
) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Да, удалить",
                    callback_data=f"admin_confirm_delete_category:{category_id}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Отмена",
                    callback_data="admin_cancel_delete_category",
                )
            ],
        ]
    )
