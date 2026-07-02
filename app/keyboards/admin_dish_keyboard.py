from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.dish import Dish


def get_admin_dishes_keyboard(dishes: list[Dish]) -> InlineKeyboardMarkup:
    keyboard = []

    for dish in dishes:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"❌ {dish.name} • {dish.price:,} ₫".replace(",", " "),
                    callback_data=f"admin_delete_dish:{dish.id}",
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


def get_confirm_delete_dish_keyboard(
    dish_id: int,
    category_id: int | None = None,
) -> InlineKeyboardMarkup:
    if category_id is None:
        confirm_callback = f"admin_confirm_delete_dish:{dish_id}"
        cancel_callback = "admin_cancel_delete_dish"
    else:
        confirm_callback = f"admin_confirm_delete_dish:{dish_id}:{category_id}"
        cancel_callback = f"admin_cancel_delete_dish:{dish_id}:{category_id}"

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Да, удалить",
                    callback_data=confirm_callback,
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Отмена",
                    callback_data=cancel_callback,
                )
            ],
        ]
    )
