from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import session_factory
from app.models.cart_item import CartItem
from app.repositories.cart_repository import CartRepository
from app.repositories.user_repository import UserRepository
from app.services.order_exceptions import UserNotFoundError


class CartService:
    """Сервис для работы с корзиной."""

    async def add(self, telegram_id: int, dish_id: int) -> CartItem:
        async with session_factory() as session:
            user, repository = await self._get_user_and_repository(
                session=session,
                telegram_id=telegram_id,
                require_user=True,
            )

            try:
                cart_item = await repository.get_cart_item(user.id, dish_id)

                if cart_item is None:
                    cart_item = await repository.create(user.id, dish_id)
                else:
                    cart_item.quantity += 1
                    await repository.update(cart_item)

                await session.commit()
                return cart_item
            except Exception:
                await session.rollback()
                raise

    async def remove(
        self,
        telegram_id: int,
        dish_id: int,
    ) -> CartItem | None:
        async with session_factory() as session:
            user, repository = await self._get_user_and_repository(
                session=session,
                telegram_id=telegram_id,
                require_user=True,
            )

            try:
                cart_item = await repository.get_cart_item(user.id, dish_id)

                if cart_item is None:
                    return None

                if cart_item.quantity == 1:
                    await repository.delete(cart_item)
                    await session.commit()
                    return None

                cart_item.quantity -= 1
                await repository.update(cart_item)
                await session.commit()

                return cart_item
            except Exception:
                await session.rollback()
                raise

    async def get_quantity(self, telegram_id: int, dish_id: int) -> int:
        async with session_factory() as session:
            user, repository = await self._get_user_and_repository(
                session=session,
                telegram_id=telegram_id,
                require_user=False,
            )

            if user is None:
                return 0

            cart_item = await repository.get_cart_item(user.id, dish_id)
            return cart_item.quantity if cart_item is not None else 0

    async def get_user_cart(self, telegram_id: int) -> list[CartItem]:
        async with session_factory() as session:
            user, repository = await self._get_user_and_repository(
                session=session,
                telegram_id=telegram_id,
                require_user=False,
            )

            if user is None:
                return []

            return await repository.get_user_cart(user.id)

    async def get_cart_summary(self, telegram_id: int) -> tuple[int, int]:
        async with session_factory() as session:
            user, repository = await self._get_user_and_repository(
                session=session,
                telegram_id=telegram_id,
                require_user=False,
            )

            if user is None:
                return 0, 0

            cart_items = await repository.get_user_cart(user.id)
            total_quantity = sum(item.quantity for item in cart_items)
            total_price = sum(item.quantity * item.dish.price for item in cart_items)

            return total_quantity, total_price

    async def clear(self, telegram_id: int) -> None:
        async with session_factory() as session:
            user, repository = await self._get_user_and_repository(
                session=session,
                telegram_id=telegram_id,
                require_user=False,
            )

            if user is None:
                return

            try:
                await repository.clear(user.id)
                await session.commit()
            except Exception:
                await session.rollback()
                raise

    @staticmethod
    async def _get_user_and_repository(
        session: AsyncSession,
        telegram_id: int,
        require_user: bool,
    ) -> tuple[object | None, CartRepository]:
        user_repository = UserRepository(session)
        cart_repository = CartRepository(session)
        user = await user_repository.get_by_telegram_id(telegram_id)

        if user is None and require_user:
            raise UserNotFoundError(
                f"Пользователь с Telegram ID {telegram_id} не найден"
            )

        return user, cart_repository
