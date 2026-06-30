from app.models.category import Category
from app.repositories.category_repository import CategoryRepository


class CategoryService:
    """Сервис для работы с категориями."""

    def __init__(self) -> None:
        self._repository = CategoryRepository()

    async def get_all(self) -> list[Category]:
        return await self._repository.get_all()

    async def get_by_callback_data(self, callback_data: str) -> Category | None:
        return await self._repository.get_by_callback_data(callback_data)
