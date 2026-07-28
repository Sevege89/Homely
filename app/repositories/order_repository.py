from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.order import Order, OrderStatus
from app.models.order_item import OrderItem


class OrderRepository:
    """Репозиторий для работы с заказами."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create_order(
        self,
        user_id: int,
        status: OrderStatus,
        total_amount: int,
        comment: str | None = None,
    ) -> Order:
        order = Order(
            user_id=user_id,
            status=status,
            total_amount=total_amount,
            comment=comment,
        )
        self._session.add(order)
        await self._session.flush()

        return order

    async def create_order_item(
        self,
        order_id: int,
        dish_id: int | None,
        dish_name: str,
        quantity: int,
        price: int,
    ) -> OrderItem:
        item = OrderItem(
            order_id=order_id,
            dish_id=dish_id,
            dish_name=dish_name,
            quantity=quantity,
            price=price,
        )
        self._session.add(item)

        return item

    async def get_by_id(self, order_id: int) -> Order | None:
        result = await self._session.execute(
            select(Order)
            .options(selectinload(Order.items))
            .where(Order.id == order_id)
        )

        return result.scalar_one_or_none()

    async def get_user_orders(self, user_id: int) -> list[Order]:
        result = await self._session.execute(
            select(Order)
            .options(selectinload(Order.items))
            .where(Order.user_id == user_id)
            .order_by(
                Order.created_at.desc(),
                Order.id.desc(),
            )
        )

        return list(result.scalars().all())

    async def get_user_order(
        self,
        order_id: int,
        user_id: int,
    ) -> Order | None:
        """Возвращает заказ, только если он принадлежит пользователю."""

        result = await self._session.execute(
            select(Order)
            .options(
                selectinload(Order.user),
                selectinload(Order.items),
            )
            .where(
                Order.id == order_id,
                Order.user_id == user_id,
            )
        )

        return result.scalar_one_or_none()

    async def get_last_orders(
        self,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Order]:
        result = await self._session.execute(
            select(Order)
            .options(
                selectinload(Order.user),
                selectinload(Order.items),
            )
            .order_by(
                Order.created_at.desc(),
                Order.id.desc(),
            )
            .offset(offset)
            .limit(limit)
        )

        return list(result.scalars().all())

    async def get_active_orders(
        self,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Order]:
        active_statuses = (
            OrderStatus.NEW,
            OrderStatus.CONFIRMED,
            OrderStatus.COOKING,
            OrderStatus.DELIVERING,
        )

        result = await self._session.execute(
            select(Order)
            .options(
                selectinload(Order.user),
                selectinload(Order.items),
            )
            .where(Order.status.in_(active_statuses))
            .order_by(
                Order.created_at.desc(),
                Order.id.desc(),
            )
            .offset(offset)
            .limit(limit)
        )

        return list(result.scalars().all())

    async def get_archived_orders(
        self,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Order]:
        archived_statuses = (
            OrderStatus.COMPLETED,
            OrderStatus.CANCELLED,
        )

        result = await self._session.execute(
            select(Order)
            .options(
                selectinload(Order.user),
                selectinload(Order.items),
            )
            .where(Order.status.in_(archived_statuses))
            .order_by(
                Order.created_at.desc(),
                Order.id.desc(),
            )
            .offset(offset)
            .limit(limit)
        )

        return list(result.scalars().all())

    async def get_order_with_user(
        self,
        order_id: int,
    ) -> Order | None:
        result = await self._session.execute(
            select(Order)
            .options(
                selectinload(Order.user),
                selectinload(Order.items),
            )
            .where(Order.id == order_id)
        )

        return result.scalar_one_or_none()

    async def update_status(
        self,
        order: Order,
        status: OrderStatus,
    ) -> Order:
        order.status = status
        await self._session.flush()

        return order