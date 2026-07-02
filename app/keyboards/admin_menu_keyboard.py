from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.category import Category
from app.models.dish import Dish


def get_admin_menu_categories_keyboard(
    categories: list[Category],
    dishes_count_by_category: dict[int, int],
) -> InlineKeyboardMarkup:
    keyboard = []

    for category in categories:
        dishes_count = dishes_count_by_category.get(category.id, 0)

        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{category.emoji} {category.name} ({dishes_count})",
                    callback_data=f"admin_menu_category:{category.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="➕ Создать категорию",
                callback_data="admin_create_category",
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


def get_admin_category_dishes_keyboard(
    category: Category,
    dishes: list[Dish],
) -> InlineKeyboardMarkup:
    keyboard = []

    for dish in dishes:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{dish.name} • {dish.price:,} ₫".replace(",", " "),
                    callback_data=f"admin_menu_dish:{dish.id}:{category.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="➕ Добавить блюдо",
                callback_data=f"admin_add_dish_to_category:{category.id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="✏️ Настройки категории",
                callback_data=f"admin_category_settings:{category.id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Назад",
                callback_data="admin_menu",
            )
        ]
    )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
