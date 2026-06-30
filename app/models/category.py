from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.dish import Dish


class Category(Base):
    """Модель категории."""

    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    emoji: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
    )

    callback_data: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    dishes: Mapped[list["Dish"]] = relationship(
        back_populates="category",
    )
