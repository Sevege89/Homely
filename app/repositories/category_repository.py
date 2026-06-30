from sqlalchemy import select

from app.database.session import session_factory
from app.models.category import Category


class CategoryRepository:
    """Репозиторий для работы с категориями."""

    async def get_all(self) -> list[Category]:
        """Получить все категории."""

        async with session_factory() as session:
            result = await session.execute(select(Category))
            return list(result.scalars().all())

    async def get_by_callback_data(self, callback_data: str) -> Category | None:
        """Получить категорию по callback_data."""

        async with session_factory() as session:
            result = await session.execute(
                select(Category).where(Category.callback_data == callback_data)
            )

            return result.scalar_one_or_none()
