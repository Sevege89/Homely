from uuid import uuid4

from sqlalchemy import delete, func, select

from app.database.session import session_factory
from app.models.category import Category
from app.models.dish import Dish


class CategoryRepository:
    """Репозиторий для работы с категориями."""

    async def get_all(self) -> list[Category]:
        async with session_factory() as session:
            result = await session.execute(select(Category))
            return list(result.scalars().all())

    async def get_by_id(self, category_id: int) -> Category | None:
        async with session_factory() as session:
            result = await session.execute(
                select(Category).where(Category.id == category_id)
            )
            return result.scalar_one_or_none()

    async def get_by_callback_data(self, callback_data: str) -> Category | None:
        async with session_factory() as session:
            result = await session.execute(
                select(Category).where(Category.callback_data == callback_data)
            )
            return result.scalar_one_or_none()

    async def create(
        self,
        name: str,
        emoji: str,
    ) -> Category:
        async with session_factory() as session:
            category = Category(
                name=name,
                emoji=emoji,
                callback_data=f"category_{uuid4().hex[:8]}",
            )

            session.add(category)
            await session.commit()
            await session.refresh(category)

            return category

    async def update_name(
        self,
        category_id: int,
        name: str,
    ) -> Category | None:
        async with session_factory() as session:
            category = await session.get(Category, category_id)

            if category is None:
                return None

            category.name = name

            await session.commit()
            await session.refresh(category)

            return category

    async def update_emoji(
        self,
        category_id: int,
        emoji: str,
    ) -> Category | None:
        async with session_factory() as session:
            category = await session.get(Category, category_id)

            if category is None:
                return None

            category.emoji = emoji

            await session.commit()
            await session.refresh(category)

            return category

    async def count_dishes(self, category_id: int) -> int:
        async with session_factory() as session:
            result = await session.execute(
                select(func.count(Dish.id)).where(Dish.category_id == category_id)
            )
            return result.scalar_one()

    async def delete_by_id(self, category_id: int) -> bool:
        async with session_factory() as session:
            category = await session.get(Category, category_id)

            if category is None:
                return False

            await session.execute(delete(Category).where(Category.id == category_id))
            await session.commit()

            return True
