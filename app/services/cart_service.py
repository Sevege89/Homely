from app.database.session import session_factory
from app.models.cart_item import CartItem
from app.repositories.cart_repository import CartRepository


class CartService:
    """Сервис для работы с корзиной."""

    async def add(self, user_id: int, dish_id: int) -> CartItem:
        async with session_factory() as session:
            repository = CartRepository(session)

            try:
                cart_item = await repository.get_cart_item(user_id, dish_id)

                if cart_item is None:
                    cart_item = await repository.create(user_id, dish_id)
                else:
                    cart_item.quantity += 1
                    await repository.update(cart_item)

                await session.commit()
                return cart_item
            except Exception:
                await session.rollback()
                raise

    async def remove(self, user_id: int, dish_id: int) -> CartItem | None:
        async with session_factory() as session:
            repository = CartRepository(session)

            try:
                cart_item = await repository.get_cart_item(user_id, dish_id)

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

    async def get_quantity(self, user_id: int, dish_id: int) -> int:
        async with session_factory() as session:
            repository = CartRepository(session)
            cart_item = await repository.get_cart_item(user_id, dish_id)

            if cart_item is None:
                return 0

            return cart_item.quantity

    async def get_user_cart(self, user_id: int) -> list[CartItem]:
        async with session_factory() as session:
            repository = CartRepository(session)
            return await repository.get_user_cart(user_id)

    async def get_cart_summary(self, user_id: int) -> tuple[int, int]:
        async with session_factory() as session:
            repository = CartRepository(session)
            cart_items = await repository.get_user_cart(user_id)

            total_quantity = 0
            total_price = 0

            for item in cart_items:
                total_quantity += item.quantity
                total_price += item.quantity * item.dish.price

            return total_quantity, total_price

    async def clear(self, user_id: int) -> None:
        async with session_factory() as session:
            repository = CartRepository(session)

            try:
                await repository.clear(user_id)
                await session.commit()
            except Exception:
                await session.rollback()
                raise
