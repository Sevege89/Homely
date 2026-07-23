from aiogram import Bot
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.order import Order, OrderStatus
from app.telegram.sender import TelegramSender
from app.utils.order_formatter import OrderFormatter
from config import ADMIN_IDS


class NotificationService:
    """Сервис отправки Telegram-уведомлений."""

    @staticmethod
    async def notify_new_order(
        bot: Bot,
        order: Order,
    ) -> None:
        text = (
            "🆕 <b>Новый заказ!</b>\n\n"
            f"{OrderFormatter.format_order_details(order)}"
        )

        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="📦 Открыть заказ",
                        callback_data=f"admin_order:{order.id}",
                    )
                ]
            ]
        )

        sender = TelegramSender(bot)

        for admin_id in ADMIN_IDS:
            try:
                await sender.send_message(
                    chat_id=admin_id,
                    text=text,
                    reply_markup=keyboard,
                )
            except Exception:
                continue

    @staticmethod
    async def notify_status_changed(
        bot: Bot,
        order: Order,
    ) -> None:
        messages = {
            OrderStatus.CONFIRMED: (
                "✅ <b>Ваш заказ подтверждён!</b>\n\n"
                "Мы приняли его в работу."
            ),
            OrderStatus.COOKING: (
                "👨‍🍳 <b>Мы начали готовить ваш заказ.</b>"
            ),
            OrderStatus.DELIVERING: (
                "🛵 <b>Курьер уже выехал!</b>\n\n"
                "Скоро заказ будет у вас."
            ),
            OrderStatus.COMPLETED: (
                "🎉 <b>Спасибо за заказ!</b>\n\n"
                "Будем рады видеть вас снова."
            ),
            OrderStatus.CANCELLED: (
                "❌ <b>К сожалению, заказ был отменён.</b>"
            ),
        }

        text = messages.get(order.status)

        if text is None:
            return

        sender = TelegramSender(bot)

        try:
            await sender.send_message(
                chat_id=order.user.telegram_id,
                text=text,
            )
        except Exception:
            pass