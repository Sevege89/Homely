from app.database.session import session_factory
from app.models.dish import Dish
from app.repositories.dish_repository import DishRepository


class DishService:
    """Сервис для работы с блюдами."""

    async def get_all(self) -> list[Dish]:
        async with session_factory() as session:
            repository = DishRepository(session)
            return await repository.get_all()

    async def get_by_id(self, dish_id: int) -> Dish | None:
        async with session_factory() as session:
            repository = DishRepository(session)
            return await repository.get_by_id(dish_id)

    async def get_by_category_id(
        self,
        category_id: int,
    ) -> list[Dish]:
        async with session_factory() as session:
            repository = DishRepository(session)
            return await repository.get_by_category_id(category_id)

    async def create(
        self,
        name: str,
        description: str,
        price: int,
        category_id: int,
        photo: str | None = None,
    ) -> Dish:
        async with session_factory() as session:
            repository = DishRepository(session)

            try:
                dish = await repository.create(
                    name=name,
                    description=description,
                    price=price,
                    category_id=category_id,
                    photo=photo,
                )
                await session.commit()
                return dish
            except Exception:
                await session.rollback()
                raise

    async def update_name(
        self,
        dish_id: int,
        name: str,
    ) -> Dish | None:
        async with session_factory() as session:
            repository = DishRepository(session)

            try:
                dish = await repository.update_name(dish_id=dish_id, name=name)
                if dish is None:
                    return None

                await session.commit()
                return dish
            except Exception:
                await session.rollback()
                raise

    async def update_description(
        self,
        dish_id: int,
        description: str,
    ) -> Dish | None:
        async with session_factory() as session:
            repository = DishRepository(session)

            try:
                dish = await repository.update_description(
                    dish_id=dish_id,
                    description=description,
                )
                if dish is None:
                    return None

                await session.commit()
                return dish
            except Exception:
                await session.rollback()
                raise

    async def update_price(
        self,
        dish_id: int,
        price: int,
    ) -> Dish | None:
        async with session_factory() as session:
            repository = DishRepository(session)

            try:
                dish = await repository.update_price(dish_id=dish_id, price=price)
                if dish is None:
                    return None

                await session.commit()
                return dish
            except Exception:
                await session.rollback()
                raise

    async def update_photo(
        self,
        dish_id: int,
        photo: str | None,
    ) -> Dish | None:
        async with session_factory() as session:
            repository = DishRepository(session)

            try:
                dish = await repository.update_photo(dish_id=dish_id, photo=photo)
                if dish is None:
                    return None

                await session.commit()
                return dish
            except Exception:
                await session.rollback()
                raise

    async def update_category(
        self,
        dish_id: int,
        category_id: int,
    ) -> Dish | None:
        async with session_factory() as session:
            repository = DishRepository(session)

            try:
                dish = await repository.update_category(
                    dish_id=dish_id,
                    category_id=category_id,
                )
                if dish is None:
                    return None

                await session.commit()
                return dish
            except Exception:
                await session.rollback()
                raise

    async def delete_by_id(self, dish_id: int) -> bool:
        async with session_factory() as session:
            repository = DishRepository(session)

            try:
                deleted = await repository.delete_by_id(dish_id)
                if not deleted:
                    return False

                await session.commit()
                return True
            except Exception:
                await session.rollback()
                raise
