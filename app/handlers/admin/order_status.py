from aiogram import F, Router
from aiogram.types import CallbackQuery

from app.handlers.admin.order_card import update_order_message
from app.models.order import OrderStatus
from app.services.admin_order_service import AdminOrderService
from app.telegram.notifications import NotificationService

router = Router()


async def change_order_status(
    callback: CallbackQuery,
    order_id: int,
    new_status: OrderStatus,
) -> None:
    """Изменяет статус заказа, уведомляет клиента и обновляет карточку."""

    service = AdminOrderService()

    try:
        order = await service.change_status(
            order_id=order_id,
            new_status=new_status,
        )
    except ValueError as error:
        await callback.answer(
            str(error),
            show_alert=True,
        )
        return

    try:
        await NotificationService.notify_status_changed(
            bot=callback.bot,
            order=order,
        )
    except Exception:
        # Ошибка отправки уведомления не должна ломать работу администратора.
        pass

    await update_order_message(
        callback=callback,
        order_id=order_id,
    )

    await callback.answer("Статус заказа обновлён")


@router.callback_query(F.data.startswith("admin_order_confirm:"))
async def confirm_order(
    callback: CallbackQuery,
) -> None:
    if not callback.data:
        return

    await change_order_status(
        callback=callback,
        order_id=int(callback.data.split(":")[1]),
        new_status=OrderStatus.CONFIRMED,
    )


@router.callback_query(F.data.startswith("admin_order_cancel:"))
async def cancel_order(
    callback: CallbackQuery,
) -> None:
    if not callback.data:
        return

    await change_order_status(
        callback=callback,
        order_id=int(callback.data.split(":")[1]),
        new_status=OrderStatus.CANCELLED,
    )


@router.callback_query(F.data.startswith("admin_order_cooking:"))
async def start_cooking_order(
    callback: CallbackQuery,
) -> None:
    if not callback.data:
        return

    await change_order_status(
        callback=callback,
        order_id=int(callback.data.split(":")[1]),
        new_status=OrderStatus.COOKING,
    )


@router.callback_query(F.data.startswith("admin_order_delivering:"))
async def start_delivering_order(
    callback: CallbackQuery,
) -> None:
    if not callback.data:
        return

    await change_order_status(
        callback=callback,
        order_id=int(callback.data.split(":")[1]),
        new_status=OrderStatus.DELIVERING,
    )


@router.callback_query(F.data.startswith("admin_order_complete:"))
async def complete_order(
    callback: CallbackQuery,
) -> None:
    if not callback.data:
        return

    await change_order_status(
        callback=callback,
        order_id=int(callback.data.split(":")[1]),
        new_status=OrderStatus.COMPLETED,
    )