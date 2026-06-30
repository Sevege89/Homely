from sqlalchemy import select

from app.constants.callbacks import (
    CATEGORY_BURGERS,
    CATEGORY_DRINKS,
    CATEGORY_PIZZA,
    CATEGORY_SNACKS,
)
from app.database.session import session_factory
from app.models.category import Category
from app.models.dish import Dish

INITIAL_CATEGORIES = [
    {
        "name": "Бургеры",
        "emoji": "🍔",
        "callback_data": CATEGORY_BURGERS,
    },
    {
        "name": "Пицца",
        "emoji": "🍕",
        "callback_data": CATEGORY_PIZZA,
    },
    {
        "name": "Закуски",
        "emoji": "🍟",
        "callback_data": CATEGORY_SNACKS,
    },
    {
        "name": "Напитки",
        "emoji": "🥤",
        "callback_data": CATEGORY_DRINKS,
    },
]

INITIAL_DISHES = [
    {
        "name": "Double Burger",
        "description": "Двойной бургер с сыром и соусом.",
        "price": 120_000,
        "photo": None,
        "category_id": 1,
    },
    {
        "name": "Cheeseburger",
        "description": "Классический чизбургер.",
        "price": 90_000,
        "photo": None,
        "category_id": 1,
    },
    {
        "name": "Cola",
        "description": "Холодная Coca-Cola.",
        "price": 25_000,
        "photo": None,
        "category_id": 4,
    },
]


async def seed_categories() -> None:
    async with session_factory() as session:
        result = await session.execute(select(Category))
        categories = result.scalars().all()

        if categories:
            return

        for category_data in INITIAL_CATEGORIES:
            category = Category(**category_data)
            session.add(category)

        await session.commit()


async def seed_dishes() -> None:
    async with session_factory() as session:
        result = await session.execute(select(Dish))
        dishes = result.scalars().all()

        if dishes:
            return

        for dish_data in INITIAL_DISHES:
            dish = Dish(**dish_data)
            session.add(dish)

        await session.commit()
