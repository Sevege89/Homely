from typing import Annotated

from aiogram import Bot
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.api.dependencies.telegram_auth import (
    get_current_telegram_id,
)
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


CurrentTelegramId = Annotated[
    int,
    Depends(get_current_telegram_id),
]


class CreateOrderRequest(BaseModel):
    """Данные для оформления заказа."""

    comment: str | None = Field(
        default=None,
        max_length=500,
    )


def serialize_order_item(item) -> dict:
    """Преобразует позицию заказа в JSON."""

    return {
        "dish_id": item.dish_id,
        "dish_name": item.dish_name,
        "quantity": item.quantity,
        "price": item.price,
        "total_amount": item.price * item.quantity,
    }


def serialize_order_history_item(order: Order) -> dict:
    """
    Преобразует заказ для списка истории.

    В списке возвращаются только основные сведения,
    чтобы не передавать лишние данные.
    """

    total_quantity = sum(
        item.quantity
        for item in order.items
    )

    return {
        "id": order.id,
        "status": order.status.value,
        "total_amount": order.total_amount,
        "total_quantity": total_quantity,
        "comment": order.comment,
        "created_at": order.created_at.isoformat(),
        "updated_at": order.updated_at.isoformat(),
    }


def serialize_user_order_details(order: Order) -> dict:
    """Преобразует полную карточку заказа пользователя в JSON."""

    customer = None

    if order.user is not None:
        customer = {
            "user_id": order.user.id,
            "telegram_id": order.user.telegram_id,
            "first_name": order.user.first_name,
            "last_name": order.user.last_name,
            "username": order.user.username,
            "delivery_name": order.user.delivery_name,
            "phone": order.user.phone,
            "address": order.user.address,
            "address_comment": order.user.address_comment,
        }

    return {
        "id": order.id,
        "status": order.status.value,
        "total_amount": order.total_amount,
        "comment": order.comment,
        "created_at": order.created_at.isoformat(),
        "updated_at": order.updated_at.isoformat(),
        "customer": customer,
        "items": [
            serialize_order_item(item)
            for item in order.items
        ],
    }


def serialize_created_order(order: Order) -> dict:
    """Преобразует только что созданный заказ в JSON."""

    return serialize_user_order_details(order)


async def notify_admins_about_order(
    order: Order,
) -> None:
    """
    Отправляет администраторам уведомление о новом заказе.

    Ошибка отправки уведомления не отменяет уже созданный заказ.
    """

    bot = Bot(token=BOT_TOKEN)

    try:
        await NotificationService.notify_new_order(
            bot=bot,
            order=order,
        )
    finally:
        await bot.session.close()


@router.get(
    "/history",
    summary="История заказов пользователя",
)
async def get_order_history(
    telegram_id: CurrentTelegramId,
) -> list[dict]:
    """
    Возвращает все заказы текущего пользователя.

    Заказы отсортированы от новых к старым.
    """

    service = OrderService()

    try:
        orders = await service.get_user_orders(
            telegram_id=telegram_id,
        )
    except UserNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    return [
        serialize_order_history_item(order)
        for order in orders
    ]


@router.get(
    "/history/{order_id}",
    summary="Конкретный заказ пользователя",
)
async def get_order_details(
    order_id: int,
    telegram_id: CurrentTelegramId,
) -> dict:
    """
    Возвращает полную информацию о конкретном заказе.

    Пользователь может получить только принадлежащий ему заказ.
    """

    if order_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Некорректный номер заказа.",
        )

    service = OrderService()

    try:
        order = await service.get_user_order(
            telegram_id=telegram_id,
            order_id=order_id,
        )
    except UserNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Заказ не найден.",
        )

    return serialize_user_order_details(order)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    summary="Оформление заказа",
)
async def create_order(
    request: CreateOrderRequest,
    telegram_id: CurrentTelegramId,
) -> dict:
    """Создаёт заказ из корзины текущего пользователя."""

    service = OrderService()

    comment = request.comment

    if comment is not None:
        comment = comment.strip() or None

    try:
        order = await service.create_order_from_cart(
            telegram_id=telegram_id,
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
        # Заказ уже сохранён в базе.
        # Ошибка Telegram не должна превращать успешный заказ
        # в ошибку оформления для пользователя.
        print(
            "Не удалось отправить уведомление "
            f"о заказе №{order.id}: {error}"
        )

    return serialize_created_order(order)