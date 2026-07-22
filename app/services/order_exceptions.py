class OrderError(Exception):
    """Базовая ошибка оформления заказа."""


class UserNotFoundError(OrderError):
    """Пользователь Telegram не найден в базе."""


class EmptyCartError(OrderError):
    """Корзина пользователя пуста."""


class InvalidCartItemError(OrderError):
    """Позиция корзины не может попасть в заказ."""
