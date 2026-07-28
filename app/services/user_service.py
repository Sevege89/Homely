from aiogram.types import User as TelegramUser

from app.database.session import session_factory
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.services.order_exceptions import UserNotFoundError


class UserService:
    """Сервис пользователей и профилей доставки."""

    async def get_by_telegram_id(
        self,
        telegram_id: int,
    ) -> User | None:
        async with session_factory() as session:
            repository = UserRepository(session)

            return await repository.get_by_telegram_id(
                telegram_id=telegram_id,
            )

    async def get_profile(
        self,
        telegram_id: int,
    ) -> User:
        user = await self.get_by_telegram_id(
            telegram_id=telegram_id,
        )

        if user is None:
            raise UserNotFoundError(
                f"Пользователь с Telegram ID "
                f"{telegram_id} не найден"
            )

        return user

    async def update_profile(
        self,
        telegram_id: int,
        delivery_name: str,
        phone: str,
        address: str,
        address_comment: str | None = None,
    ) -> User:
        async with session_factory() as session:
            repository = UserRepository(session)

            try:
                user = await repository.get_by_telegram_id(
                    telegram_id=telegram_id,
                )

                if user is None:
                    raise UserNotFoundError(
                        f"Пользователь с Telegram ID "
                        f"{telegram_id} не найден"
                    )

                user = await repository.update_profile(
                    user=user,
                    delivery_name=delivery_name,
                    phone=phone,
                    address=address,
                    address_comment=address_comment,
                )

                await session.commit()

                return user

            except Exception:
                await session.rollback()
                raise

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