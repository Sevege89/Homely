from app.models.cart_item import CartItem
from app.repositories.cart_repository import CartRepository


class CartService:
    """Сервис для работы с корзиной."""

    def __init__(self) -> None:
        self._repository = CartRepository()

    async def add(self, user_id: int, dish_id: int) -> CartItem:
        cart_item = await self._repository.get_cart_item(user_id, dish_id)

        if cart_item is None:
            return await self._repository.create(user_id, dish_id)

        cart_item.quantity += 1
        await self._repository.update(cart_item)

        return cart_item

    async def remove(self, user_id: int, dish_id: int) -> CartItem | None:
        cart_item = await self._repository.get_cart_item(user_id, dish_id)

        if cart_item is None:
            return None

        if cart_item.quantity == 1:
            await self._repository.delete(cart_item)
            return None

        cart_item.quantity -= 1
        await self._repository.update(cart_item)

        return cart_item

    async def get_quantity(self, user_id: int, dish_id: int) -> int:
        cart_item = await self._repository.get_cart_item(user_id, dish_id)

        if cart_item is None:
            return 0

        return cart_item.quantity

    async def get_user_cart(self, user_id: int) -> list[CartItem]:
        return await self._repository.get_user_cart(user_id)

    async def get_cart_summary(self, user_id: int) -> tuple[int, int]:
        cart_items = await self.get_user_cart(user_id)

        total_quantity = 0
        total_price = 0

        for item in cart_items:
            total_quantity += item.quantity
            total_price += item.quantity * item.dish.price

        return total_quantity, total_price

    async def clear(self, user_id: int) -> None:
        await self._repository.clear(user_id)
