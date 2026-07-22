from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.cart_item import CartItem


class CartRepository:
    """Репозиторий для работы с корзиной."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_user_cart(self, user_id: int) -> list[CartItem]:
        """Получить все позиции корзины пользователя."""

        result = await self._session.execute(
            select(CartItem)
            .options(selectinload(CartItem.dish))
            .where(CartItem.user_id == user_id)
        )

        return list(result.scalars().all())

    async def get_cart_item(
        self,
        user_id: int,
        dish_id: int,
    ) -> CartItem | None:
        """Получить конкретную позицию корзины."""

        result = await self._session.execute(
            select(CartItem)
            .options(selectinload(CartItem.dish))
            .where(
                CartItem.user_id == user_id,
                CartItem.dish_id == dish_id,
            )
        )

        return result.scalar_one_or_none()

    async def create(
        self,
        user_id: int,
        dish_id: int,
    ) -> CartItem:
        """Создать новую позицию в корзине."""

        cart_item = CartItem(
            user_id=user_id,
            dish_id=dish_id,
            quantity=1,
        )

        self._session.add(cart_item)
        await self._session.flush()

        return cart_item

    async def update(self, cart_item: CartItem) -> None:
        """Обновить существующую позицию."""

        await self._session.flush()

    async def delete(self, cart_item: CartItem) -> None:
        """Удалить позицию из корзины."""

        await self._session.delete(cart_item)

    async def clear(self, user_id: int) -> None:
        """Полностью очистить корзину пользователя."""

        result = await self._session.execute(
            select(CartItem)
            .options(selectinload(CartItem.dish))
            .where(CartItem.user_id == user_id)
        )

        cart_items = result.scalars().all()

        for item in cart_items:
            await self._session.delete(item)
