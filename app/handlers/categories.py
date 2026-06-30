from aiogram import F, Router
from aiogram.types import CallbackQuery

from app.constants.callbacks import BACK_TO_CATEGORIES
from app.constants.texts import MENU_TEXT
from app.keyboards.dish_keyboard import get_dish_keyboard
from app.keyboards.menu_keyboard import get_menu_keyboard
from app.services.cart_service import CartService
from app.services.category_service import CategoryService
from app.services.dish_card_service import DishCardService
from app.services.dish_service import DishService

router = Router()


@router.callback_query(F.data == BACK_TO_CATEGORIES)
async def back_to_categories_handler(callback: CallbackQuery) -> None:
    await callback.answer()

    category_service = CategoryService()
    categories = await category_service.get_all()

    await callback.message.edit_text(
        text=MENU_TEXT,
        reply_markup=get_menu_keyboard(categories),
        parse_mode="HTML",
    )


@router.callback_query(F.data.startswith("category_"))
async def category_handler(callback: CallbackQuery) -> None:
    await callback.answer()

    user_id = callback.from_user.id

    category_service = CategoryService()
    dish_service = DishService()
    cart_service = CartService()

    category = await category_service.get_by_callback_data(callback.data)

    if category is None:
        await callback.message.edit_text("Категория не найдена.")
        return

    dishes = await dish_service.get_by_category_id(category.id)

    if not dishes:
        await callback.message.edit_text(
            text=f"{category.emoji} <b>{category.name}</b>\n\nПока здесь нет блюд.",
            parse_mode="HTML",
        )
        return

    dish = dishes[0]

    quantity = await cart_service.get_quantity(user_id, dish.id)
    cart_quantity, cart_total_price = await cart_service.get_cart_summary(user_id)

    text = DishCardService.build(
        dish=dish,
        index=0,
        total=len(dishes),
    )

    keyboard = get_dish_keyboard(
        dish=dish,
        index=0,
        total=len(dishes),
        quantity=quantity,
        cart_quantity=cart_quantity,
        cart_total_price=cart_total_price,
    )

    await callback.message.edit_text(
        text=text,
        reply_markup=keyboard,
    )
