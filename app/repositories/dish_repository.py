from sqlalchemy import select

from app.database.session import session_factory
from app.models.dish import Dish


class DishRepository:
    """Репозиторий для работы с блюдами."""

    async def get_all(self) -> list[Dish]:
        """Получить все блюда."""

        async with session_factory() as session:
            result = await session.execute(select(Dish))
            return list(result.scalars().all())

    async def get_by_id(self, dish_id: int) -> Dish | None:
        """Получить блюдо по ID."""

        async with session_factory() as session:
            result = await session.execute(select(Dish).where(Dish.id == dish_id))

            return result.scalar_one_or_none()

    async def get_by_category_id(
        self,
        category_id: int,
    ) -> list[Dish]:
        """Получить блюда категории."""

        async with session_factory() as session:
            result = await session.execute(
                select(Dish).where(Dish.category_id == category_id)
            )

            return list(result.scalars().all())
