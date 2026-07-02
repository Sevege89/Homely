from aiogram import F, Router
from aiogram.types import CallbackQuery

from app.keyboards.dish_keyboard import get_dish_keyboard
from app.services.cart_service import CartService
from app.services.dish_card_service import DishCardService
from app.services.dish_service import DishService

router = Router()


@router.callback_query(F.data.startswith("next:"))
async def next_dish_handler(callback: CallbackQuery) -> None:
    await callback.answer()

    _, category_id, index = callback.data.split(":")

    category_id = int(category_id)
    index = int(index)
    user_id = callback.from_user.id

    dish_service = DishService()
    cart_service = CartService()

    dishes = await dish_service.get_by_category_id(category_id)

    next_index = index + 1
    dish = dishes[next_index]

    quantity = await cart_service.get_quantity(user_id, dish.id)
    cart_quantity, cart_total_price = await cart_service.get_cart_summary(user_id)

    text = DishCardService.build(
        dish=dish,
        index=next_index,
        total=len(dishes),
    )

    keyboard = get_dish_keyboard(
        dish=dish,
        index=next_index,
        total=len(dishes),
        quantity=quantity,
        cart_quantity=cart_quantity,
        cart_total_price=cart_total_price,
    )

    await DishCardService.send_or_replace(
        callback=callback,
        dish=dish,
        text=text,
        keyboard=keyboard,
    )


@router.callback_query(F.data.startswith("prev:"))
async def previous_dish_handler(callback: CallbackQuery) -> None:
    await callback.answer()

    _, category_id, index = callback.data.split(":")

    category_id = int(category_id)
    index = int(index)
    user_id = callback.from_user.id

    dish_service = DishService()
    cart_service = CartService()

    dishes = await dish_service.get_by_category_id(category_id)

    previous_index = index - 1
    dish = dishes[previous_index]

    quantity = await cart_service.get_quantity(user_id, dish.id)
    cart_quantity, cart_total_price = await cart_service.get_cart_summary(user_id)

    text = DishCardService.build(
        dish=dish,
        index=previous_index,
        total=len(dishes),
    )

    keyboard = get_dish_keyboard(
        dish=dish,
        index=previous_index,
        total=len(dishes),
        quantity=quantity,
        cart_quantity=cart_quantity,
        cart_total_price=cart_total_price,
    )

    await DishCardService.send_or_replace(
        callback=callback,
        dish=dish,
        text=text,
        keyboard=keyboard,
    )
