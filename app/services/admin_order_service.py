from app.database.session import session_factory
from app.models.order import Order, OrderStatus
from app.repositories.order_repository import OrderRepository


class AdminOrderService:
    """Сервис работы администратора с заказами."""

    _ALLOWED_TRANSITIONS: dict[OrderStatus, tuple[OrderStatus, ...]] = {
        OrderStatus.NEW: (
            OrderStatus.CONFIRMED,
            OrderStatus.CANCELLED,
        ),
        OrderStatus.CONFIRMED: (
            OrderStatus.COOKING,
        ),
        OrderStatus.COOKING: (
            OrderStatus.DELIVERING,
        ),
        OrderStatus.DELIVERING: (
            OrderStatus.COMPLETED,
        ),
        OrderStatus.COMPLETED: (),
        OrderStatus.CANCELLED: (),
    }

    async def get_last_orders(
        self,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Order]:
        async with session_factory() as session:
            repository = OrderRepository(session)

            return await repository.get_last_orders(
                limit=limit,
                offset=offset,
            )

    async def get_active_orders(
        self,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Order]:
        async with session_factory() as session:
            repository = OrderRepository(session)

            return await repository.get_active_orders(
                limit=limit,
                offset=offset,
            )

    async def get_archived_orders(
        self,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Order]:
        async with session_factory() as session:
            repository = OrderRepository(session)

            return await repository.get_archived_orders(
                limit=limit,
                offset=offset,
            )

    async def get_order(
        self,
        order_id: int,
    ) -> Order | None:
        async with session_factory() as session:
            repository = OrderRepository(session)

            return await repository.get_order_with_user(order_id)

    async def change_status(
        self,
        order_id: int,
        new_status: OrderStatus,
    ) -> Order:
        async with session_factory() as session:
            repository = OrderRepository(session)

            order = await repository.get_order_with_user(order_id)

            if order is None:
                raise ValueError("Заказ не найден.")

            allowed_statuses = self._ALLOWED_TRANSITIONS.get(
                order.status,
                (),
            )

            if new_status not in allowed_statuses:
                raise ValueError(
                    f"Нельзя изменить статус "
                    f"{order.status.value} → {new_status.value}"
                )

            await repository.update_status(
                order=order,
                status=new_status,
            )

            await session.commit()

            return order