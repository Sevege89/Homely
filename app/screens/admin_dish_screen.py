from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.dish import Dish


class AdminDishScreen:
    """Экран карточки блюда в панели управления."""

    @staticmethod
    def build_text(dish: Dish) -> str:
        formatted_price = f"{dish.price:,}".replace(",", " ")

        return (
            f"<b>{dish.name}</b>\n\n"
            f"{dish.description}\n\n"
            f"💰 {formatted_price} ₫\n\n"
            "━━━━━━━━━━━━\n\n"
            "Выберите действие:"
        )

    @staticmethod
    def build_keyboard(
        dish: Dish,
        category_id: int,
    ) -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="✏️ Название",
                        callback_data=f"admin_edit_dish_name:{dish.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="📝 Описание",
                        callback_data=f"admin_edit_dish_description:{dish.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="💰 Цена",
                        callback_data=f"admin_edit_dish_price:{dish.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="📷 Фото",
                        callback_data=f"admin_edit_dish_photo:{dish.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="🗑 Удалить",
                        callback_data=f"admin_delete_dish:{dish.id}:{category_id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="⬅️ Назад",
                        callback_data=f"admin_menu_category:{category_id}",
                    )
                ],
            ]
        )
