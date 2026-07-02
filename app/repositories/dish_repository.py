from sqlalchemy import delete, select

from app.database.session import session_factory
from app.models.cart_item import CartItem
from app.models.dish import Dish


class DishRepository:
    """Репозиторий для работы с блюдами."""

    async def get_all(self) -> list[Dish]:
        async with session_factory() as session:
            result = await session.execute(select(Dish))
            return list(result.scalars().all())

    async def get_by_id(self, dish_id: int) -> Dish | None:
        async with session_factory() as session:
            result = await session.execute(select(Dish).where(Dish.id == dish_id))
            return result.scalar_one_or_none()

    async def get_by_category_id(self, category_id: int) -> list[Dish]:
        async with session_factory() as session:
            result = await session.execute(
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
        async with session_factory() as session:
            dish = Dish(
                name=name,
                description=description,
                price=price,
                category_id=category_id,
                photo=photo,
            )

            session.add(dish)
            await session.commit()
            await session.refresh(dish)

            return dish

    async def delete_by_id(self, dish_id: int) -> bool:
        async with session_factory() as session:
            dish = await session.get(Dish, dish_id)

            if dish is None:
                return False

            await session.execute(delete(CartItem).where(CartItem.dish_id == dish_id))

            await session.delete(dish)
            await session.commit()

            return True
