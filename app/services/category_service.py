from app.models.category import Category
from app.repositories.category_repository import CategoryRepository


class CategoryService:
    """Сервис для работы с категориями."""

    def __init__(self) -> None:
        self._repository = CategoryRepository()

    async def get_all(self) -> list[Category]:
        return await self._repository.get_all()

    async def get_by_id(self, category_id: int) -> Category | None:
        return await self._repository.get_by_id(category_id)

    async def get_by_callback_data(self, callback_data: str) -> Category | None:
        return await self._repository.get_by_callback_data(callback_data)

    async def create(
        self,
        name: str,
        emoji: str,
    ) -> Category:
        return await self._repository.create(
            name=name,
            emoji=emoji,
        )

    async def can_delete(self, category_id: int) -> bool:
        dishes_count = await self._repository.count_dishes(category_id)
        return dishes_count == 0

    async def delete_by_id(self, category_id: int) -> bool:
        return await self._repository.delete_by_id(category_id)
