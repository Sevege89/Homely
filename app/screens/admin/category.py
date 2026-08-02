from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.category import Category

CATEGORY_ICONS = [
    "🍔",
    "🍕",
    "🍟",
    "🥤",
    "🍣",
    "🍜",
    "🍰",
    "☕",
    "🌮",
    "🍗",
    "🥗",
    "🍤",
    "🍹",
    "🧋",
    "🍱",
    "🔥",
]


class AdminCategoryScreen:
    """Экран карточки категории в панели управления."""

    @staticmethod
    def build_text(
        category: Category,
        dishes_count: int,
    ) -> str:
        category_title = f"{category.emoji} {category.name}".strip()
        icon_status = category.emoji if category.emoji else "Без иконки"

        return (
            f"<b>{category_title}</b>\n\n"
            f"📦 Блюд: {dishes_count}\n"
            f"😀 Иконка: {icon_status}\n\n"
            "━━━━━━━━━━━━\n\n"
            "Выберите действие:"
        )

    @staticmethod
    def build_keyboard(category: Category) -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="✏️ Название",
                        callback_data=f"admin_edit_category_name:{category.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="😀 Иконка",
                        callback_data=f"admin_edit_category_icon:{category.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="➕ Добавить блюдо",
                        callback_data=f"admin_add_dish_to_category:{category.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="🗑 Удалить категорию",
                        callback_data=f"admin_delete_category:{category.id}",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="⬅️ Назад",
                        callback_data=f"admin_menu_category:{category.id}",
                    )
                ],
            ]
        )

    @staticmethod
    def build_cancel_keyboard(category_id: int) -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="⬅️ Назад",
                        callback_data=f"admin_category_settings:{category_id}",
                    )
                ]
            ]
        )

    @staticmethod
    def build_create_cancel_keyboard() -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="❌ Отмена",
                        callback_data="admin_menu",
                    )
                ]
            ]
        )

    @staticmethod
    def build_create_icon_keyboard() -> InlineKeyboardMarkup:
        keyboard = []

        row = []
        for index, icon in enumerate(CATEGORY_ICONS, start=1):
            row.append(
                InlineKeyboardButton(
                    text=icon,
                    callback_data=f"admin_create_category_icon:{icon}",
                )
            )

            if index % 4 == 0:
                keyboard.append(row)
                row = []

        if row:
            keyboard.append(row)

        keyboard.append(
            [
                InlineKeyboardButton(
                    text="❌ Без иконки",
                    callback_data="admin_create_category_icon:none",
                )
            ]
        )

        keyboard.append(
            [
                InlineKeyboardButton(
                    text="⌨️ Своя иконка",
                    callback_data="admin_create_category_custom_icon",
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

    @staticmethod
    def build_icon_keyboard(category_id: int) -> InlineKeyboardMarkup:
        keyboard = []

        row = []
        for index, icon in enumerate(CATEGORY_ICONS, start=1):
            row.append(
                InlineKeyboardButton(
                    text=icon,
                    callback_data=f"admin_set_category_icon:{category_id}:{icon}",
                )
            )

            if index % 4 == 0:
                keyboard.append(row)
                row = []

        if row:
            keyboard.append(row)

        keyboard.append(
            [
                InlineKeyboardButton(
                    text="❌ Без иконки",
                    callback_data=f"admin_set_category_icon:{category_id}:none",
                )
            ]
        )

        keyboard.append(
            [
                InlineKeyboardButton(
                    text="⌨️ Своя",
                    callback_data=f"admin_custom_category_icon:{category_id}",
                )
            ]
        )

        keyboard.append(
            [
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data=f"admin_category_settings:{category_id}",
                )
            ]
        )

        return InlineKeyboardMarkup(inline_keyboard=keyboard)
