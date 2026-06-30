from app.models.cart_item import CartItem


class CartViewService:
    """Сервис формирования текста корзины."""

    @staticmethod
    def build(cart_items: list[CartItem]) -> str:
        if not cart_items:
            return "🧾 <b>Ваш заказ</b>\n\nКорзина пока пустая."

        lines = ["🧾 <b>Ваш заказ</b>\n"]

        total_price = 0

        for item in cart_items:
            item_total = item.quantity * item.dish.price
            total_price += item_total

            formatted_item_total = f"{item_total:,}".replace(",", " ")

            lines.append(
                f"🍽 <b>{item.dish.name}</b> ×{item.quantity}\n"
                f"{formatted_item_total} ₫"
            )

        formatted_total = f"{total_price:,}".replace(",", " ")

        lines.append("━━━━━━━━━━━━")
        lines.append(f"💰 <b>Итого: {formatted_total} ₫</b>")

        return "\n\n".join(lines)
