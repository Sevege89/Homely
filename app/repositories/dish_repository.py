from sqlalchemy import select

from app.database.session import session_factory
from app.models.dish import Dish


class DishRepository:
    """Репозиторий для работы с блюдами."""

    async def get_by_category_id(self, category_id: int) -> list[Dish]:
        """Получить все блюда категории."""

        async with session_factory() as session:
            result = await session.execute(
                select(Dish).where(Dish.category_id == category_id)
            )

            return list(result.scalars().all())
