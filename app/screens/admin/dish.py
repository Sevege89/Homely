from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.dish import Dish


class AdminDishScreen:
    """Экран карточки блюда в панели управления."""

    @staticmethod
    def build_text(dish: Dish) -> str:
        formatted_price = f"{dish.price:,}".replace(",", " ")
        photo_status = "✅ Добавлено" if dish.photo else "❌ Нет"

        return (
            f"<b>{dish.name}</b>\n\n"
            f"{dish.description}\n\n"
            f"💰 {formatted_price} ₫\n"
            f"📷 Фото: {photo_status}\n\n"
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
                        callback_data=(f"admin_edit_dish_name:{dish.id}:{category_id}"),
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="📝 Описание",
                        callback_data=(
                            f"admin_edit_dish_description:{dish.id}:{category_id}"
                        ),
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="💰 Цена",
                        callback_data=(
                            f"admin_edit_dish_price:{dish.id}:{category_id}"
                        ),
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="📷 Фото",
                        callback_data=(
                            f"admin_edit_dish_photo:{dish.id}:{category_id}"
                        ),
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="📂 Категория",
                        callback_data=(
                            f"admin_edit_dish_category:{dish.id}:{category_id}"
                        ),
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="🗑 Удалить",
                        callback_data=(f"admin_delete_dish:{dish.id}:{category_id}"),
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

    @staticmethod
    def build_cancel_keyboard(
        dish_id: int,
        category_id: int,
    ) -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="⬅️ Назад",
                        callback_data=(
                            f"admin_cancel_edit_dish:{dish_id}:{category_id}"
                        ),
                    )
                ]
            ]
        )

    @staticmethod
    def build_photo_keyboard(
        dish_id: int,
        category_id: int,
    ) -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="❌ Удалить фото",
                        callback_data=(
                            f"admin_remove_dish_photo:{dish_id}:{category_id}"
                        ),
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="⬅️ Назад",
                        callback_data=(
                            f"admin_cancel_edit_dish:{dish_id}:{category_id}"
                        ),
                    )
                ],
            ]
        )
