from aiogram import F, Router
from aiogram.types import CallbackQuery

from app.constants.callbacks import ADD_DISH, REMOVE_DISH
from app.keyboards.dish_keyboard import get_dish_keyboard
from app.services.cart_service import CartService
from app.services.dish_card_service import DishCardService
from app.services.dish_service import DishService

router = Router()


@router.callback_query(F.data.startswith(f"{ADD_DISH}:"))
async def add_dish_handler(callback: CallbackQuery) -> None:
    await callback.answer("✅ Добавлено в корзину")

    _, dish_id, category_id, index = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)
    index = int(index)
    user_id = callback.from_user.id

    cart_service = CartService()
    dish_service = DishService()

    cart_item = await cart_service.add(user_id, dish_id)
    dishes = await dish_service.get_by_category_id(category_id)

    dish = dishes[index]

    text = DishCardService.build(dish=dish, index=index, total=len(dishes))

    keyboard = get_dish_keyboard(
        dish=dish,
        index=index,
        total=len(dishes),
        quantity=cart_item.quantity,
    )

    await callback.message.edit_text(text=text, reply_markup=keyboard)


@router.callback_query(F.data.startswith(f"{REMOVE_DISH}:"))
async def remove_dish_handler(callback: CallbackQuery) -> None:
    await callback.answer("➖ Убрано из корзины")

    _, dish_id, category_id, index = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)
    index = int(index)
    user_id = callback.from_user.id

    cart_service = CartService()
    dish_service = DishService()

    cart_item = await cart_service.remove(user_id, dish_id)
    dishes = await dish_service.get_by_category_id(category_id)

    dish = dishes[index]
    quantity = cart_item.quantity if cart_item else 0

    text = DishCardService.build(dish=dish, index=index, total=len(dishes))

    keyboard = get_dish_keyboard(
        dish=dish,
        index=index,
        total=len(dishes),
        quantity=quantity,
    )

    await callback.message.edit_text(text=text, reply_markup=keyboard)
