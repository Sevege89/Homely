from aiogram.types import User as TelegramUser

from app.database.session import session_factory
from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:
    """Сервис для работы с пользователями Telegram."""

    async def get_by_telegram_id(
        self,
        telegram_id: int,
    ) -> User | None:
        async with session_factory() as session:
            repository = UserRepository(session)
            return await repository.get_by_telegram_id(telegram_id)

    async def create_or_update(
        self,
        telegram_user: TelegramUser,
    ) -> User:
        async with session_factory() as session:
            repository = UserRepository(session)

            try:
                user = await repository.get_by_telegram_id(
                    telegram_id=telegram_user.id,
                )

                if user is None:
                    user = await repository.create(
                        telegram_id=telegram_user.id,
                        username=telegram_user.username,
                        first_name=telegram_user.first_name,
                        last_name=telegram_user.last_name,
                        language_code=telegram_user.language_code,
                    )
                else:
                    user = await repository.update_telegram_data(
                        user=user,
                        username=telegram_user.username,
                        first_name=telegram_user.first_name,
                        last_name=telegram_user.last_name,
                        language_code=telegram_user.language_code,
                    )

                await session.commit()
                return user
            except Exception:
                await session.rollback()
                raise
