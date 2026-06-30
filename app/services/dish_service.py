from app.models.dish import Dish
from app.repositories.dish_repository import DishRepository


class DishService:
    """Сервис для работы с блюдами."""

    def __init__(self) -> None:
        self._repository = DishRepository()

    async def get_by_category_id(self, category_id: int) -> list[Dish]:
        return await self._repository.get_by_category_id(category_id)
