from aiogram.types import User as TelegramUser

from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:
    """Сервис для работы с пользователями Telegram."""

    def __init__(self) -> None:
        self._repository = UserRepository()

    async def get_by_telegram_id(
        self,
        telegram_id: int,
    ) -> User | None:
        return await self._repository.get_by_telegram_id(telegram_id)

    async def create_or_update(
        self,
        telegram_user: TelegramUser,
    ) -> User:
        user = await self._repository.get_by_telegram_id(
            telegram_id=telegram_user.id,
        )

        if user is None:
            return await self._repository.create(
                telegram_id=telegram_user.id,
                username=telegram_user.username,
                first_name=telegram_user.first_name,
                last_name=telegram_user.last_name,
                language_code=telegram_user.language_code,
            )

        updated_user = await self._repository.update(
            user_id=user.id,
            username=telegram_user.username,
            first_name=telegram_user.first_name,
            last_name=telegram_user.last_name,
            language_code=telegram_user.language_code,
        )

        if updated_user is None:
            raise RuntimeError(f"Не удалось обновить пользователя с ID {user.id}")

        return updated_user
