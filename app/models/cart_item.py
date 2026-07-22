from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.dish import Dish
    from app.models.user import User


class CartItem(Base):
    """Позиция в корзине пользователя."""

    __tablename__ = "cart_items"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    dish_id: Mapped[int] = mapped_column(
        ForeignKey("dishes.id"),
        nullable=False,
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )

    dish: Mapped["Dish"] = relationship(
        back_populates="cart_items",
    )

    user: Mapped["User"] = relationship(
        back_populates="cart_items",
    )
