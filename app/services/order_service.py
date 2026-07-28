from app.database.session import session_factory
from app.models.order import Order, OrderStatus
from app.repositories.cart_repository import CartRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.user_repository import UserRepository
from app.services.order_exceptions import (
    EmptyCartError,
    InvalidCartItemError,
    UserNotFoundError,
)


class OrderService:
    """Сервис оформления заказов и получения истории заказов."""

    async def create_order_from_cart(
        self,
        telegram_id: int,
        comment: str | None = None,
    ) -> Order:
        async with session_factory() as session:
            user_repository = UserRepository(session)
            cart_repository = CartRepository(session)
            order_repository = OrderRepository(session)

            try:
                user = await user_repository.get_by_telegram_id(telegram_id)
                if user is None:
                    raise UserNotFoundError(
                        f"Пользователь с Telegram ID {telegram_id} не найден"
                    )

                cart_items = await cart_repository.get_user_cart(user.id)
                if not cart_items:
                    raise EmptyCartError("Корзина пуста")

                total_amount = 0

                for cart_item in cart_items:
                    if cart_item.quantity <= 0:
                        raise InvalidCartItemError(
                            f"Некорректное количество для позиции "
                            f"{cart_item.id}"
                        )

                    if cart_item.dish is None:
                        raise InvalidCartItemError(
                            f"Блюдо для позиции {cart_item.id} не найдено"
                        )

                    if cart_item.dish.price < 0:
                        raise InvalidCartItemError(
                            f"Некорректная цена блюда {cart_item.dish.id}"
                        )

                    total_amount += (
                        cart_item.dish.price * cart_item.quantity
                    )

                order = await order_repository.create_order(
                    user_id=user.id,
                    status=OrderStatus.NEW,
                    total_amount=total_amount,
                    comment=comment,
                )

                for cart_item in cart_items:
                    dish = cart_item.dish

                    await order_repository.create_order_item(
                        order_id=order.id,
                        dish_id=dish.id,
                        dish_name=dish.name,
                        quantity=cart_item.quantity,
                        price=dish.price,
                    )

                await cart_repository.clear(user.id)
                await session.commit()

                loaded_order = await order_repository.get_order_with_user(
                    order.id,
                )

                if loaded_order is None:
                    raise RuntimeError(
                        "Не удалось загрузить созданный заказ."
                    )

                return loaded_order

            except Exception:
                await session.rollback()
                raise

    async def get_user_orders(
        self,
        telegram_id: int,
    ) -> list[Order]:
        """Возвращает историю заказов пользователя."""

        async with session_factory() as session:
            user_repository = UserRepository(session)
            order_repository = OrderRepository(session)

            user = await user_repository.get_by_telegram_id(telegram_id)

            if user is None:
                raise UserNotFoundError(
                    f"Пользователь с Telegram ID {telegram_id} не найден"
                )

            return await order_repository.get_user_orders(user.id)

    async def get_user_order(
        self,
        telegram_id: int,
        order_id: int,
    ) -> Order | None:
        """Возвращает заказ, если он принадлежит пользователю."""

        async with session_factory() as session:
            user_repository = UserRepository(session)
            order_repository = OrderRepository(session)

            user = await user_repository.get_by_telegram_id(telegram_id)

            if user is None:
                raise UserNotFoundError(
                    f"Пользователь с Telegram ID {telegram_id} не найден"
                )

            return await order_repository.get_user_order(
                order_id=order_id,
                user_id=user.id,
            )