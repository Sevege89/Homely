from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    """Репозиторий для работы с пользователями."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_telegram_id(
        self,
        telegram_id: int,
    ) -> User | None:
        result = await self._session.execute(
            select(User).where(
                User.telegram_id == telegram_id,
            )
        )

        return result.scalar_one_or_none()

    async def create(
        self,
        telegram_id: int,
        first_name: str,
        username: str | None = None,
        last_name: str | None = None,
        language_code: str | None = None,
    ) -> User:
        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            last_name=last_name,
            language_code=language_code,
        )

        self._session.add(user)
        await self._session.flush()

        return user

    async def update_telegram_data(
        self,
        user: User,
        username: str | None,
        first_name: str,
        last_name: str | None,
        language_code: str | None,
    ) -> User:
        user.username = username
        user.first_name = first_name
        user.last_name = last_name
        user.language_code = language_code

        return user

    async def update_profile(
        self,
        user: User,
        delivery_name: str,
        phone: str,
        address: str,
        address_comment: str | None,
    ) -> User:
        user.delivery_name = delivery_name
        user.phone = phone
        user.address = address
        user.address_comment = address_comment

        await self._session.flush()

        return user