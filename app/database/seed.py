from sqlalchemy import select

from app.database.session import session_factory
from app.models.category import Category

INITIAL_CATEGORIES = [
    {
        "name": "Бургеры",
        "emoji": "🍔",
        "callback_data": "category_burgers",
    },
    {
        "name": "Пицца",
        "emoji": "🍕",
        "callback_data": "category_pizza",
    },
    {
        "name": "Закуски",
        "emoji": "🍟",
        "callback_data": "category_snacks",
    },
    {
        "name": "Напитки",
        "emoji": "🥤",
        "callback_data": "category_drinks",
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
