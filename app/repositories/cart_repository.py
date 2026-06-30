from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database.session import session_factory
from app.models.cart_item import CartItem


class CartRepository:
    """Репозиторий для работы с корзиной."""

    async def get_user_cart(self, user_id: int) -> list[CartItem]:
        """Получить все позиции корзины пользователя."""

        async with session_factory() as session:
            result = await session.execute(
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

        async with session_factory() as session:
            result = await session.execute(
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

        async with session_factory() as session:
            cart_item = CartItem(
                user_id=user_id,
                dish_id=dish_id,
                quantity=1,
            )

            session.add(cart_item)
            await session.commit()
            await session.refresh(cart_item)

            return cart_item

    async def update(self, cart_item: CartItem) -> None:
        """Обновить существующую позицию."""

        async with session_factory() as session:
            await session.merge(cart_item)
            await session.commit()

    async def delete(self, cart_item: CartItem) -> None:
        """Удалить позицию из корзины."""

        async with session_factory() as session:
            await session.delete(await session.merge(cart_item))
            await session.commit()

    async def clear(self, user_id: int) -> None:
        """Полностью очистить корзину пользователя."""

        async with session_factory() as session:
            result = await session.execute(
                select(CartItem).where(CartItem.user_id == user_id)
            )

            cart_items = result.scalars().all()

            for item in cart_items:
                await session.delete(item)

            await session.commit()
