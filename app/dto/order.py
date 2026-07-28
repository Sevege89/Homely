from datetime import datetime

from pydantic import BaseModel, ConfigDict


class OrderItemDTO(BaseModel):
    """Позиция заказа для передачи между слоями приложения."""

    model_config = ConfigDict(frozen=True)

    dish_id: int
    dish_name: str
    quantity: int
    price: int
    total_amount: int


class OrderCustomerDTO(BaseModel):
    """Данные клиента, связанные с заказом."""

    model_config = ConfigDict(frozen=True)

    user_id: int
    telegram_id: int
    first_name: str
    last_name: str | None
    username: str | None
    phone: str | None


class OrderDTO(BaseModel):
    """Заказ для Telegram-бота, API и будущего Mini App."""

    model_config = ConfigDict(frozen=True)

    id: int
    status: str
    total_amount: int
    comment: str | None
    created_at: datetime
    updated_at: datetime
    customer: OrderCustomerDTO
    items: list[OrderItemDTO]