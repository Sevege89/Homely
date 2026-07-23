from aiogram import F, Router
from aiogram.enums import ParseMode
from aiogram.types import CallbackQuery

from app.keyboards.admin_orders_keyboard import get_admin_order_keyboard
from app.services.admin_order_service import AdminOrderService
from app.utils.order_formatter import OrderFormatter

router = Router()


async def update_order_message(
    callback: CallbackQuery,
    order_id: int,
) -> None:
    """Обновляет карточку заказа в текущем сообщении."""

    if not callback.message:
        return

    service = AdminOrderService()
    order = await service.get_order(order_id)

    if order is None:
        await callback.answer(
            "Заказ не найден",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        OrderFormatter.format_order_details(order),
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_order_keyboard(order),
    )


@router.callback_query(F.data.startswith("admin_order:"))
async def open_order(
    callback: CallbackQuery,
) -> None:
    if not callback.data:
        return

    order_id = int(callback.data.split(":")[1])

    await update_order_message(
        callback=callback,
        order_id=order_id,
    )

    await callback.answer()