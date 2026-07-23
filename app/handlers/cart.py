from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery

from app.constants.callbacks import ADD_DISH, CLEAR_CART, OPEN_CART, REMOVE_DISH
from app.keyboards.cart_keyboard import get_cart_keyboard
from app.keyboards.dish_keyboard import get_dish_keyboard
from app.services.cart_service import CartService
from app.services.cart_view_service import CartViewService
from app.services.dish_card_service import DishCardService
from app.services.dish_service import DishService
from app.services.order_exceptions import (
    EmptyCartError,
    UserNotFoundError,
)
from app.services.order_service import OrderService
from app.states.active_menu import set_active_menu_message_id
from app.telegram.notifications import NotificationService

router = Router()


@router.callback_query(F.data == OPEN_CART)
async def open_cart_handler(callback: CallbackQuery) -> None:
    await callback.answer()

    user_id = callback.from_user.id

    cart_service = CartService()
    cart_items = await cart_service.get_user_cart(user_id)

    text = CartViewService.build(cart_items)

    if callback.message:
        try:
            await callback.message.delete()
        except TelegramBadRequest:
            pass

        sent_message = await callback.message.answer(
            text=text,
            reply_markup=get_cart_keyboard(has_items=bool(cart_items)),
            parse_mode="HTML",
        )

        set_active_menu_message_id(
            user_id=user_id,
            message_id=sent_message.message_id,
        )


@router.callback_query(F.data == CLEAR_CART)
async def clear_cart_handler(callback: CallbackQuery) -> None:
    await callback.answer("🗑 Корзина очищена")

    user_id = callback.from_user.id

    cart_service = CartService()
    await cart_service.clear(user_id)

    text = CartViewService.build([])

    if callback.message:
        await callback.message.edit_text(
            text=text,
            reply_markup=get_cart_keyboard(has_items=False),
            parse_mode="HTML",
        )


@router.callback_query(F.data == "checkout")
async def checkout_handler(callback: CallbackQuery) -> None:
    await callback.answer()

    try:
        order = await OrderService().create_order_from_cart(
            telegram_id=callback.from_user.id,
        )
    except EmptyCartError:
        if callback.message:
            await callback.message.edit_text(
                text="🧾 <b>Ваш заказ</b>\n\nКорзина пока пустая.",
                reply_markup=get_cart_keyboard(has_items=False),
                parse_mode="HTML",
            )
        return
    except UserNotFoundError:
        if callback.message:
            await callback.message.edit_text(
                "Не удалось оформить заказ. Сначала отправьте /start."
            )
        return
    except Exception:
        if callback.message:
            await callback.message.edit_text(
                "Не удалось оформить заказ. Попробуйте ещё раз позже."
            )
        return

    # Отправка уведомления администраторам.
    # Ошибка уведомления не должна влиять на оформление заказа.
    try:
        await NotificationService.notify_new_order(
            bot=callback.bot,
            order=order,
        )
    except Exception:
        pass

    formatted_total = f"{order.total_amount:,}".replace(",", " ")

    if callback.message:
        await callback.message.edit_text(
            "✅ <b>Заказ успешно оформлен!</b>\n\n"
            f"Номер заказа: <b>{order.id}</b>\n"
            f"Сумма: <b>{formatted_total} ₫</b>",
            parse_mode="HTML",
        )


@router.callback_query(F.data.startswith(f"{ADD_DISH}:"))
async def add_dish_handler(callback: CallbackQuery) -> None:
    await callback.answer()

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
    cart_quantity, cart_total_price = await cart_service.get_cart_summary(user_id)

    text = DishCardService.build(
        dish=dish,
        index=index,
        total=len(dishes),
    )

    keyboard = get_dish_keyboard(
        dish=dish,
        index=index,
        total=len(dishes),
        quantity=cart_item.quantity,
        cart_quantity=cart_quantity,
        cart_total_price=cart_total_price,
    )

    await DishCardService.send_or_replace(
        callback=callback,
        dish=dish,
        text=text,
        keyboard=keyboard,
    )


@router.callback_query(F.data.startswith(f"{REMOVE_DISH}:"))
async def remove_dish_handler(callback: CallbackQuery) -> None:
    await callback.answer()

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
    cart_quantity, cart_total_price = await cart_service.get_cart_summary(user_id)

    text = DishCardService.build(
        dish=dish,
        index=index,
        total=len(dishes),
    )

    keyboard = get_dish_keyboard(
        dish=dish,
        index=index,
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