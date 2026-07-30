from aiogram.types import (
    KeyboardButton,
    ReplyKeyboardMarkup,
    WebAppInfo,
)

from app.constants.buttons import (
    ADMIN_PANEL_BUTTON,
    OPEN_HOMELY_BUTTON,
)
from config import WEB_APP_URL


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text=OPEN_HOMELY_BUTTON,
                web_app=WebAppInfo(
                    url=WEB_APP_URL,
                ),
            ),
        ],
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