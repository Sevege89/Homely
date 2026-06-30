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
