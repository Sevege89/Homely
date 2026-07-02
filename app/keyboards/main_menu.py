from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from app.constants.buttons import ADMIN_PANEL_BUTTON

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
        [
            KeyboardButton(text=ADMIN_PANEL_BUTTON),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите действие...",
)
