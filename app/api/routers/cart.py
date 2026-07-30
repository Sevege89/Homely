from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.api.dependencies.telegram_auth import (
    get_current_telegram_id,
)
from app.services.cart_service import CartService
from app.services.order_exceptions import UserNotFoundError


router = APIRouter(
    prefix="/cart",
    tags=["Cart"],
)


CurrentTelegramId = Annotated[
    int,
    Depends(get_current_telegram_id),
]


class CartItemRequest(BaseModel):
    dish_id: int = Field(gt=0)


@router.get("")
async def get_cart(
    telegram_id: CurrentTelegramId,
) -> dict:
    service = CartService()

    return await service.get_cart_data(
        telegram_id,
    )


@router.post("/add")
async def add_cart_item(
    request: CartItemRequest,
    telegram_id: CurrentTelegramId,
) -> dict:
    service = CartService()

    try:
        await service.add(
            telegram_id=telegram_id,
            dish_id=request.dish_id,
        )

        return await service.get_cart_data(
            telegram_id,
        )

    except UserNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error


@router.post("/remove")
async def remove_cart_item(
    request: CartItemRequest,
    telegram_id: CurrentTelegramId,
) -> dict:
    service = CartService()

    try:
        await service.remove(
            telegram_id=telegram_id,
            dish_id=request.dish_id,
        )

        return await service.get_cart_data(
            telegram_id,
        )

    except UserNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error


@router.delete("")
async def clear_cart(
    telegram_id: CurrentTelegramId,
) -> dict:
    service = CartService()

    await service.clear(
        telegram_id,
    )

    return {
        "items": [],
        "total_quantity": 0,
        "total_price": 0,
    }