import asyncio

from aiogram import Bot, Dispatcher

from app.database.seed import seed_categories, seed_dishes
from app.handlers.admin import router as admin_router
from app.handlers.cart import router as cart_router
from app.handlers.categories import router as categories_router
from app.handlers.menu import router as menu_router
from app.handlers.navigation import router as navigation_router
from app.handlers.start import router as start_router
from app.handlers.user_orders import router as user_orders_router
from config import BOT_TOKEN


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    await seed_categories()
    await seed_dishes()

    dp.include_router(start_router)
    dp.include_router(menu_router)
    dp.include_router(categories_router)
    dp.include_router(navigation_router)
    dp.include_router(cart_router)
    dp.include_router(user_orders_router)
    dp.include_router(admin_router)

    print("✅ Бот успешно запущен")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())