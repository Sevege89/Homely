from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InputMediaPhoto, Message

from app.models.dish import Dish
from app.states.active_menu import set_active_menu_message_id


class DishCardService:
    """Сервис формирования и отображения карточки блюда."""

    @staticmethod
    def build(
        dish: Dish,
        index: int,
        total: int,
    ) -> str:
        return (
            f"<b>{dish.name}</b>\n\n"
            f"{dish.description}\n\n"
            f"💰 {dish.price:,} ₫\n\n"
            f"────────────\n"
            f"{index + 1}/{total}"
        ).replace(",", " ")

    @staticmethod
    async def send_or_replace(
        callback: CallbackQuery,
        dish: Dish,
        text: str,
        keyboard: InlineKeyboardMarkup,
    ) -> Message:
        message = callback.message

        if message is None:
            raise RuntimeError("Callback message is missing")

        has_current_photo = bool(message.photo)

        # Фото → Фото: самый быстрый вариант
        if has_current_photo and dish.photo:
            await message.edit_media(
                media=InputMediaPhoto(
                    media=dish.photo,
                    caption=text,
                    parse_mode="HTML",
                ),
                reply_markup=keyboard,
            )

            set_active_menu_message_id(
                user_id=callback.from_user.id,
                message_id=message.message_id,
            )

            return message

        # Текст → Текст: тоже быстро
        if not has_current_photo and not dish.photo:
            await message.edit_text(
                text=text,
                reply_markup=keyboard,
                parse_mode="HTML",
            )

            set_active_menu_message_id(
                user_id=callback.from_user.id,
                message_id=message.message_id,
            )

            return message

        # Фото → Текст или Текст → Фото: Telegram не всегда умеет красиво
        # менять тип сообщения,
        # поэтому тут оставляем безопасный вариант удалить и отправить заново.
        try:
            await message.delete()
        except TelegramBadRequest:
            pass

        if dish.photo:
            sent_message = await message.answer_photo(
                photo=dish.photo,
                caption=text,
                reply_markup=keyboard,
                parse_mode="HTML",
            )
        else:
            sent_message = await message.answer(
                text=text,
                reply_markup=keyboard,
                parse_mode="HTML",
            )

        set_active_menu_message_id(
            user_id=callback.from_user.id,
            message_id=sent_message.message_id,
        )

        return sent_message
