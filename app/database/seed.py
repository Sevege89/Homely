from sqlalchemy import select

from app.constants.callbacks import (
    CATEGORY_BURGERS,
    CATEGORY_DRINKS,
    CATEGORY_PIZZA,
    CATEGORY_SNACKS,
)
from app.database.session import session_factory
from app.models.category import Category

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
