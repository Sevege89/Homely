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

    async def get_by_category_id(
        self,
        category_id: int,
    ) -> list[Dish]:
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

    async def update_name(
        self,
        dish_id: int,
        name: str,
    ) -> Dish | None:
        return await self._repository.update_name(
            dish_id=dish_id,
            name=name,
        )

    async def update_description(
        self,
        dish_id: int,
        description: str,
    ) -> Dish | None:
        return await self._repository.update_description(
            dish_id=dish_id,
            description=description,
        )

    async def update_price(
        self,
        dish_id: int,
        price: int,
    ) -> Dish | None:
        return await self._repository.update_price(
            dish_id=dish_id,
            price=price,
        )

    async def update_photo(
        self,
        dish_id: int,
        photo: str | None,
    ) -> Dish | None:
        return await self._repository.update_photo(
            dish_id=dish_id,
            photo=photo,
        )

    async def update_category(
        self,
        dish_id: int,
        category_id: int,
    ) -> Dish | None:
        return await self._repository.update_category(
            dish_id=dish_id,
            category_id=category_id,
        )

    async def delete_by_id(self, dish_id: int) -> bool:
        return await self._repository.delete_by_id(dish_id)
