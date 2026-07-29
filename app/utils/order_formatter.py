from app.models.order import Order, OrderStatus


class OrderFormatter:
    """Форматирование заказов для сообщений Telegram."""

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
        """Форматирует сумму во вьетнамских донгах."""

        formatted_amount = f"{amount:,}".replace(",", " ")

        return f"{formatted_amount} ₫"

    @classmethod
    def format_status(
        cls,
        status: OrderStatus,
    ) -> str:
        """Возвращает понятное название статуса."""

        return cls._STATUS_LABELS.get(
            status,
            status.value,
        )

    @classmethod
    def format_orders_list(
        cls,
        orders: list[Order],
    ) -> str:
        """Формирует список заказов для администратора."""

        if not orders:
            return (
                "<b>📦 Последние заказы</b>\n\n"
                "Заказов пока нет."
            )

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
        """Формирует историю заказов пользователя."""

        if not orders:
            return (
                "<b>📦 Мои заказы</b>\n\n"
                "У вас пока нет оформленных заказов."
            )

        return (
            "<b>📦 Мои заказы</b>\n\n"
            "Выберите заказ:"
        )

    @classmethod
    def format_items(
        cls,
        order: Order,
    ) -> str:
        """Формирует состав заказа."""

        if not order.items:
            return "В заказе нет позиций."

        lines: list[str] = []

        for item in order.items:
            item_total = item.price * item.quantity

            lines.append(
                f"• <b>{item.dish_name}</b>\n"
                f"  {item.quantity} × "
                f"{cls.format_money(item.price)} = "
                f"{cls.format_money(item_total)}"
            )

        return "\n\n".join(lines)

    @classmethod
    def format_order_details(
        cls,
        order: Order,
    ) -> str:
        """Формирует полную карточку заказа для администратора."""

        customer_name = (
            order.user.delivery_name
            or order.user.first_name
        )

        if (
            not order.user.delivery_name
            and order.user.last_name
        ):
            customer_name = (
                f"{customer_name} "
                f"{order.user.last_name}"
            )

        phone = order.user.phone or "Не указан"
        address = order.user.address or "Не указан"

        address_comment = (
            order.user.address_comment
            or "Нет"
        )

        telegram_username = (
            f"@{order.user.username}"
            if order.user.username
            else "Не указан"
        )

        lines = [
            f"<b>📦 Новый заказ №{order.id}</b>",
            "",
            f"<b>Статус:</b> "
            f"{cls.format_status(order.status)}",
            "",
            "<b>👤 Получатель</b>",
            customer_name,
            "",
            "<b>📞 Телефон</b>",
            phone,
            "",
            "<b>📍 Адрес доставки</b>",
            address,
            "",
            "<b>📝 Комментарий к адресу</b>",
            address_comment,
            "",
            "<b>💬 Telegram</b>",
            telegram_username,
            "",
            "<b>🍔 Состав заказа</b>",
            cls.format_items(order),
            "",
            f"<b>💰 Итого:</b> "
            f"{cls.format_money(order.total_amount)}",
        ]

        if order.comment:
            lines.extend(
                [
                    "",
                    "<b>💬 Комментарий к заказу</b>",
                    order.comment,
                ]
            )

        return "\n".join(lines)

    @classmethod
    def format_user_order_details(
        cls,
        order: Order,
    ) -> str:
        """Формирует карточку заказа для пользователя."""

        lines = [
            f"<b>📦 Заказ №{order.id}</b>",
            "",
            f"<b>Статус:</b> "
            f"{cls.format_status(order.status)}",
            "",
            "<b>🍔 Состав заказа</b>",
            cls.format_items(order),
            "",
            f"<b>💰 Итого:</b> "
            f"{cls.format_money(order.total_amount)}",
        ]

        if order.comment:
            lines.extend(
                [
                    "",
                    "<b>💬 Комментарий к заказу</b>",
                    order.comment,
                ]
            )

        return "\n".join(lines)