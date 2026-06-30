from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

menu_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🍔 Бургеры",
                callback_data="category_burgers",
            )
        ],
        [
            InlineKeyboardButton(
                text="🍕 Пицца",
                callback_data="category_pizza",
            )
        ],
        [
            InlineKeyboardButton(
                text="🍟 Закуски",
                callback_data="category_snacks",
            )
        ],
        [
            InlineKeyboardButton(
                text="🥤 Напитки",
                callback_data="category_drinks",
            )
        ],
    ]
)
