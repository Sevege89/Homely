from app.database.session import session_factory
from app.models.category import Category
from app.repositories.category_repository import CategoryRepository


class CategoryService:
    """Сервис для работы с категориями."""

    async def get_all(self) -> list[Category]:
        async with session_factory() as session:
            repository = CategoryRepository(session)
            return await repository.get_all()

    async def get_by_id(self, category_id: int) -> Category | None:
        async with session_factory() as session:
            repository = CategoryRepository(session)
            return await repository.get_by_id(category_id)

    async def get_by_callback_data(self, callback_data: str) -> Category | None:
        async with session_factory() as session:
            repository = CategoryRepository(session)
            return await repository.get_by_callback_data(callback_data)

    async def create(
        self,
        name: str,
        emoji: str,
    ) -> Category:
        async with session_factory() as session:
            repository = CategoryRepository(session)

            try:
                category = await repository.create(name=name, emoji=emoji)
                await session.commit()
                return category
            except Exception:
                await session.rollback()
                raise

    async def update_name(
        self,
        category_id: int,
        name: str,
    ) -> Category | None:
        async with session_factory() as session:
            repository = CategoryRepository(session)

            try:
                category = await repository.update_name(
                    category_id=category_id,
                    name=name,
                )
                if category is None:
                    return None

                await session.commit()
                return category
            except Exception:
                await session.rollback()
                raise

    async def update_emoji(
        self,
        category_id: int,
        emoji: str,
    ) -> Category | None:
        async with session_factory() as session:
            repository = CategoryRepository(session)

            try:
                category = await repository.update_emoji(
                    category_id=category_id,
                    emoji=emoji,
                )
                if category is None:
                    return None

                await session.commit()
                return category
            except Exception:
                await session.rollback()
                raise

    async def get_dishes_count(self, category_id: int) -> int:
        async with session_factory() as session:
            repository = CategoryRepository(session)
            return await repository.count_dishes(category_id)

    async def can_delete(self, category_id: int) -> bool:
        async with session_factory() as session:
            repository = CategoryRepository(session)
            dishes_count = await repository.count_dishes(category_id)
            return dishes_count == 0

    async def delete_by_id(self, category_id: int) -> bool:
        async with session_factory() as session:
            repository = CategoryRepository(session)

            try:
                deleted = await repository.delete_by_id(category_id)
                if not deleted:
                    return False

                await session.commit()
                return True
            except Exception:
                await session.rollback()
                raise
