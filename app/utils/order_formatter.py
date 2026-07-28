from app.models.order import Order, OrderStatus


class OrderFormatter:
    """Форматирование информации о заказах для сообщений Telegram."""

    _STATUS_LABELS: dict[OrderStatus, str] = {
        OrderStatus.NEW: "🆕 Новый",
        OrderStatus.CONFIRMED: "✅ Подтверждён",
        OrderStatus.COOKING: "👨‍🍳 Готовится",
        OrderStatus.DELIVERING: "🛵 Доставляется",
        OrderStatus.COMPLETED: "✔ Выполнен",
        OrderStatus.CANCELLED: "❌ Отменён",
    }

    @staticmethod
    def format_money(amount: int) -> str:
        return f"{amount:,}".replace(",", " ") + " ₫"

    @classmethod
    def format_status(cls, status: OrderStatus) -> str:
        return cls._STATUS_LABELS.get(status, status.value)

    @classmethod
    def format_orders_list(
        cls,
        orders: list[Order],
    ) -> str:
        """Список заказов для администратора."""

        lines = [
            "<b>📦 Последние заказы</b>",
            "",
        ]

        for order in orders:
            lines.append(
                f"№{order.id} | "
                f"{cls.format_status(order.status)} | "
                f"{cls.format_money(order.total_amount)}"
            )

        return "\n".join(lines)

    @classmethod
    def format_user_orders_list(
        cls,
        orders: list[Order],
    ) -> str:
        """История заказов пользователя."""

        if not orders:
            return (
                "<b>📦 Мои заказы</b>\n\n"
                "У вас пока нет оформленных заказов."
            )

        lines = [
            "<b>📦 Мои заказы</b>",
            "",
            "Выберите заказ:",
        ]

        return "\n".join(lines)

    @classmethod
    def format_items(
        cls,
        order: Order,
    ) -> str:
        """Формирует список позиций заказа."""

        if not order.items:
            return "Нет позиций."

        lines: list[str] = []

        for item in order.items:
            item_total = item.price * item.quantity

            lines.append(
                f"🍽 {item.dish_name}\n"
                f"{item.quantity} × "
                f"{cls.format_money(item.price)}"
                f" = "
                f"{cls.format_money(item_total)}"
            )

        return "\n\n".join(lines)

    @classmethod
    def format_order_details(
        cls,
        order: Order,
    ) -> str:
        """Карточка заказа для администратора."""

        customer_name = order.user.first_name

        if order.user.last_name:
            customer_name += f" {order.user.last_name}"

        phone = order.user.phone or "Не указан"

        username = (
            f"@{order.user.username}"
            if order.user.username
            else "Не указан"
        )

        lines = [
            f"<b>📦 Заказ №{order.id}</b>",
            "",
            f"Статус: {cls.format_status(order.status)}",
            "",
            "<b>👤 Клиент</b>",
            f"Имя: {customer_name}",
            f"Телефон: {phone}",
            f"Telegram: {username}",
            "",
            "<b>🍽 Состав заказа</b>",
            cls.format_items(order),
            "",
            f"<b>💰 Итого:</b> {cls.format_money(order.total_amount)}",
        ]

        if order.comment:
            lines.extend(
                [
                    "",
                    "<b>💬 Комментарий</b>",
                    order.comment,
                ]
            )

        return "\n".join(lines)

    @classmethod
    def format_user_order_details(
        cls,
        order: Order,
    ) -> str:
        """Карточка заказа для пользователя."""

        lines = [
            f"<b>📦 Заказ №{order.id}</b>",
            "",
            f"<b>Статус:</b> {cls.format_status(order.status)}",
            "",
            "<b>🍽 Состав заказа</b>",
            cls.format_items(order),
            "",
            f"<b>💰 Итого:</b> {cls.format_money(order.total_amount)}",
        ]

        if order.comment:
            lines.extend(
                [
                    "",
                    "<b>💬 Комментарий</b>",
                    order.comment,
                ]
            )

        return "\n".join(lines)