from app.models.dish import Dish


class DishCardService:
    """Сервис формирования карточки блюда."""

    @staticmethod
    def build(
        dish: Dish,
        index: int,
        total: int,
    ) -> str:
        """Собрать текст карточки блюда."""

        return (
            f"{dish.name}\n\n"
            f"{dish.description}\n\n"
            f"💰 {dish.price:,} ₫\n\n"
            f"────────────\n"
            f"{index + 1}/{total}"
        ).replace(",", " ")
