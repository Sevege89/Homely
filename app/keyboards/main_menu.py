from aiogram.types import (
    KeyboardButton,
    ReplyKeyboardMarkup,
)

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🍔 Меню"),
            KeyboardButton(text="🛒 Корзина"),
        ],
        [
            KeyboardButton(text="📦 Мои заказы"),
            KeyboardButton(text="☎️ Контакты"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите действие...",
)
