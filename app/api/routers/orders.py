from aiogram import Bot
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field

from app.models.order import Order
from app.services.order_exceptions import (
    EmptyCartError,
    InvalidCartItemError,
    UserNotFoundError,
)
from app.services.order_service import OrderService
from app.telegram.notifications import NotificationService
from config import BOT_TOKEN

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


class CreateOrderRequest(BaseModel):
    telegram_id: int = Field(gt=0)
    comment: str | None = Field(
        default=None,
        max_length=500,
    )


def serialize_order(order: Order) -> dict:
    return {
        "id": order.id,
        "status": order.status.value,
        "total_amount": order.total_amount,
        "comment": order.comment,
        "created_at": order.created_at.isoformat(),
        "updated_at": order.updated_at.isoformat(),
        "customer": {
            "user_id": order.user.id,
            "telegram_id": order.user.telegram_id,
            "first_name": order.user.first_name,
            "last_name": order.user.last_name,
            "username": order.user.username,
            "phone": order.user.phone,
        },
        "items": [
            {
                "dish_id": item.dish_id,
                "dish_name": item.dish_name,
                "quantity": item.quantity,
                "price": item.price,
                "total_amount": item.price * item.quantity,
            }
            for item in order.items
        ],
    }


async def notify_admins_about_order(order: Order) -> None:
    """
    Отправляет администраторам уведомление о новом заказе.

    Ошибка Telegram не отменяет уже созданный заказ.
    """

    bot = Bot(token=BOT_TOKEN)

    try:
        await NotificationService.notify_new_order(
            bot=bot,
            order=order,
        )
    finally:
        await bot.session.close()


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
)
async def create_order(
    request: CreateOrderRequest,
) -> dict:
    service = OrderService()

    comment = request.comment

    if comment is not None:
        comment = comment.strip() or None

    try:
        order = await service.create_order_from_cart(
            telegram_id=request.telegram_id,
            comment=comment,
        )

    except UserNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    except EmptyCartError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    except InvalidCartItemError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        ) from error

    try:
        await notify_admins_about_order(order)
    except Exception as error:
        # Заказ уже создан в базе.
        # Ошибка уведомления не должна возвращать пользователю ошибку оформления.
        print(
            f"Не удалось отправить уведомление "
            f"о заказе №{order.id}: {error}"
        )

    return serialize_order(order)