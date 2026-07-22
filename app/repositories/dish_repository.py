from sqlalchemy import delete, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.cart_item import CartItem
from app.models.dish import Dish
from app.models.order_item import OrderItem


class DishRepository:
    """Репозиторий для работы с блюдами."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_all(self) -> list[Dish]:
        result = await self._session.execute(select(Dish))
        return list(result.scalars().all())

    async def get_by_id(self, dish_id: int) -> Dish | None:
        result = await self._session.execute(select(Dish).where(Dish.id == dish_id))
        return result.scalar_one_or_none()

    async def get_by_category_id(
        self,
        category_id: int,
    ) -> list[Dish]:
        result = await self._session.execute(
            select(Dish).where(Dish.category_id == category_id)
        )
        return list(result.scalars().all())

    async def create(
        self,
        name: str,
        description: str,
        price: int,
        category_id: int,
        photo: str | None = None,
    ) -> Dish:
        dish = Dish(
            name=name,
            description=description,
            price=price,
            category_id=category_id,
            photo=photo,
        )

        self._session.add(dish)
        await self._session.flush()

        return dish

    async def update_name(
        self,
        dish_id: int,
        name: str,
    ) -> Dish | None:
        dish = await self._session.get(Dish, dish_id)

        if dish is None:
            return None

        dish.name = name
        return dish

    async def update_description(
        self,
        dish_id: int,
        description: str,
    ) -> Dish | None:
        dish = await self._session.get(Dish, dish_id)

        if dish is None:
            return None

        dish.description = description
        return dish

    async def update_price(
        self,
        dish_id: int,
        price: int,
    ) -> Dish | None:
        dish = await self._session.get(Dish, dish_id)

        if dish is None:
            return None

        dish.price = price
        return dish

    async def update_photo(
        self,
        dish_id: int,
        photo: str | None,
    ) -> Dish | None:
        dish = await self._session.get(Dish, dish_id)

        if dish is None:
            return None

        dish.photo = photo
        return dish

    async def update_category(
        self,
        dish_id: int,
        category_id: int,
    ) -> Dish | None:
        dish = await self._session.get(Dish, dish_id)

        if dish is None:
            return None

        dish.category_id = category_id
        return dish

    async def delete_by_id(self, dish_id: int) -> bool:
        dish = await self._session.get(Dish, dish_id)

        if dish is None:
            return False

        await self._session.execute(delete(CartItem).where(CartItem.dish_id == dish_id))
        await self._session.execute(
            update(OrderItem).where(OrderItem.dish_id == dish_id).values(dish_id=None)
        )
        await self._session.delete(dish)

        return True
