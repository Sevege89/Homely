from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Базовый класс для всех моделей."""

    pass


# Импортируем модели, чтобы SQLAlchemy "увидел" их
import app.models  # noqa: E402,F401
