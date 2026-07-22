from uuid import uuid4

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import Category
from app.models.dish import Dish


class CategoryRepository:
    """Репозиторий для работы с категориями."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_all(self) -> list[Category]:
        result = await self._session.execute(select(Category))
        return list(result.scalars().all())

    async def get_by_id(self, category_id: int) -> Category | None:
        result = await self._session.execute(
            select(Category).where(Category.id == category_id)
        )
        return result.scalar_one_or_none()

    async def get_by_callback_data(self, callback_data: str) -> Category | None:
        result = await self._session.execute(
            select(Category).where(Category.callback_data == callback_data)
        )
        return result.scalar_one_or_none()

    async def create(
        self,
        name: str,
        emoji: str,
    ) -> Category:
        category = Category(
            name=name,
            emoji=emoji,
            callback_data=f"category_{uuid4().hex[:8]}",
        )

        self._session.add(category)
        await self._session.flush()

        return category

    async def update_name(
        self,
        category_id: int,
        name: str,
    ) -> Category | None:
        category = await self._session.get(Category, category_id)

        if category is None:
            return None

        category.name = name
        return category

    async def update_emoji(
        self,
        category_id: int,
        emoji: str,
    ) -> Category | None:
        category = await self._session.get(Category, category_id)

        if category is None:
            return None

        category.emoji = emoji
        return category

    async def count_dishes(self, category_id: int) -> int:
        result = await self._session.execute(
            select(func.count(Dish.id)).where(Dish.category_id == category_id)
        )
        return result.scalar_one()

    async def delete_by_id(self, category_id: int) -> bool:
        category = await self._session.get(Category, category_id)

        if category is None:
            return False

        await self._session.delete(category)
        return True
