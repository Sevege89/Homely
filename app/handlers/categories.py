from aiogram import F, Router
from aiogram.types import CallbackQuery

from app.services.category_service import CategoryService
from app.services.dish_service import DishService

router = Router()


@router.callback_query(F.data.startswith("category_"))
async def category_handler(callback: CallbackQuery) -> None:
    await callback.answer()

    category_service = CategoryService()
    dish_service = DishService()

    category = await category_service.get_by_callback_data(callback.data)

    if category is None:
        await callback.message.edit_text(
            text="Категория не найдена.",
            parse_mode="HTML",
        )
        return

    dishes = await dish_service.get_by_category_id(category.id)

    if not dishes:
        await callback.message.edit_text(
            text=f"{category.emoji} <b>{category.name}</b>\n\nПока здесь нет блюд.",
            parse_mode="HTML",
        )
        return

    dishes_text = "\n\n".join(
        f"🍽 <b>{dish.name}</b>\n"
        f"{dish.description}\n"
        f"💰 {dish.price:,} VND".replace(",", " ")
        for dish in dishes
    )

    await callback.message.edit_text(
        text=f"{category.emoji} <b>{category.name}</b>\n\n{dishes_text}",
        parse_mode="HTML",
    )
