import asyncio
import os

import uvicorn
from aiogram import Bot, Dispatcher

from app.api.main import app as api_app
from app.database.seed import seed_categories, seed_dishes
from app.handlers.admin import router as admin_router
from app.handlers.cart import router as cart_router
from app.handlers.categories import router as categories_router
from app.handlers.menu import router as menu_router
from app.handlers.navigation import router as navigation_router
from app.handlers.start import router as start_router
from app.handlers.user_orders import router as user_orders_router
from config import BOT_TOKEN


async def run_api() -> None:
    """
    Запускает FastAPI и Mini App.

    Локально используется порт 8000.
    На Railway используется порт из переменной PORT.
    """

    port = int(
        os.getenv(
            "PORT",
            "8000",
        )
    )

    config = uvicorn.Config(
        app=api_app,
        host="0.0.0.0",
        port=port,
        log_level="info",
    )

    server = uvicorn.Server(config)

    await server.serve()


async def main() -> None:
    bot = Bot(
        token=BOT_TOKEN,
    )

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

    print("🚀 Запускаем Telegram-бота и FastAPI")

    api_task = asyncio.create_task(
        run_api(),
        name="fastapi",
    )

    bot_task = asyncio.create_task(
        dp.start_polling(
            bot,
            handle_signals=False,
            close_bot_session=False,
        ),
        name="telegram-bot",
    )

    try:
        done_tasks, _ = await asyncio.wait(
            {
                api_task,
                bot_task,
            },
            return_when=asyncio.FIRST_COMPLETED,
        )

        for task in done_tasks:
            task.result()

    finally:
        for task in (
            api_task,
            bot_task,
        ):
            if not task.done():
                task.cancel()

        await asyncio.gather(
            api_task,
            bot_task,
            return_exceptions=True,
        )

        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())