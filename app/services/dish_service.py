from app.models.dish import Dish
from app.repositories.dish_repository import DishRepository


class DishService:
    """Сервис для работы с блюдами."""

    def __init__(self) -> None:
        self._repository = DishRepository()

    async def get_all(self) -> list[Dish]:
        return await self._repository.get_all()

    async def get_by_id(self, dish_id: int) -> Dish | None:
        return await self._repository.get_by_id(dish_id)

    async def get_by_category_id(self, category_id: int) -> list[Dish]:
        return await self._repository.get_by_category_id(category_id)

    async def create(
        self,
        name: str,
        description: str,
        price: int,
        category_id: int,
        photo: str | None = None,
    ) -> Dish:
        return await self._repository.create(
            name=name,
            description=description,
            price=price,
            category_id=category_id,
            photo=photo,
        )

    async def delete_by_id(self, dish_id: int) -> bool:
        return await self._repository.delete_by_id(dish_id)
