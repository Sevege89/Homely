from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field, field_validator

from app.api.dependencies.telegram_auth import (
    get_current_telegram_id,
)
from app.models.user import User
from app.services.order_exceptions import UserNotFoundError
from app.services.user_service import UserService


router = APIRouter(
    prefix="/profile",
    tags=["Profile"],
)


CurrentTelegramId = Annotated[
    int,
    Depends(get_current_telegram_id),
]


class UpdateProfileRequest(BaseModel):
    delivery_name: str = Field(
        min_length=2,
        max_length=150,
    )

    phone: str = Field(
        min_length=6,
        max_length=30,
    )

    address: str = Field(
        min_length=5,
        max_length=500,
    )

    address_comment: str | None = Field(
        default=None,
        max_length=500,
    )

    @field_validator(
        "delivery_name",
        "phone",
        "address",
        mode="before",
    )
    @classmethod
    def strip_required_fields(
        cls,
        value: str,
    ) -> str:
        return value.strip()

    @field_validator(
        "address_comment",
        mode="before",
    )
    @classmethod
    def normalize_comment(
        cls,
        value: str | None,
    ) -> str | None:
        if value is None:
            return None

        return value.strip() or None


def serialize_profile(
    user: User,
) -> dict:
    return {
        "telegram_id": user.telegram_id,
        "delivery_name": user.delivery_name or "",
        "phone": user.phone or "",
        "address": user.address or "",
        "address_comment": user.address_comment or "",
        "is_complete": bool(
            user.delivery_name
            and user.phone
            and user.address
        ),
    }


@router.get("")
async def get_profile(
    telegram_id: CurrentTelegramId,
) -> dict:
    service = UserService()

    try:
        user = await service.get_profile(
            telegram_id=telegram_id,
        )

    except UserNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    return serialize_profile(user)


@router.put("")
async def update_profile(
    request: UpdateProfileRequest,
    telegram_id: CurrentTelegramId,
) -> dict:
    service = UserService()

    try:
        user = await service.update_profile(
            telegram_id=telegram_id,
            delivery_name=request.delivery_name,
            phone=request.phone,
            address=request.address,
            address_comment=request.address_comment,
        )

    except UserNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    return serialize_profile(user)