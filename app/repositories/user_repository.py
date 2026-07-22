from sqlalchemy import select

from app.database.session import session_factory
from app.models.user import User


class UserRepository:
    """Репозиторий для работы с пользователями."""

    async def get_by_telegram_id(
        self,
        telegram_id: int,
    ) -> User | None:
        async with session_factory() as session:
            result = await session.execute(
                select(User).where(User.telegram_id == telegram_id)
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
        async with session_factory() as session:
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                last_name=last_name,
                language_code=language_code,
            )

            session.add(user)

            await session.commit()
            await session.refresh(user)

            return user

    async def update(
        self,
        user_id: int,
        first_name: str,
        username: str | None = None,
        last_name: str | None = None,
        language_code: str | None = None,
    ) -> User | None:
        async with session_factory() as session:
            user = await session.get(User, user_id)

            if user is None:
                return None

            user.username = username
            user.first_name = first_name
            user.last_name = last_name
            user.language_code = language_code

            await session.commit()
            await session.refresh(user)

            return user
