from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)

from app.constants.buttons import OPEN_HOMELY_BUTTON
from config import WEB_APP_URL


web_app_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=OPEN_HOMELY_BUTTON,
                web_app=WebAppInfo(
                    url=WEB_APP_URL,
                ),
            ),
        ],
    ],
)