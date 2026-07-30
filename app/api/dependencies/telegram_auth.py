from datetime import datetime, timedelta, timezone
from typing import Annotated

from aiogram.utils.web_app import safe_parse_webapp_init_data
from fastapi import Header, HTTPException, status

from config import BOT_TOKEN


MAX_INIT_DATA_AGE = timedelta(hours=24)
ALLOWED_CLOCK_SKEW = timedelta(minutes=5)


async def get_current_telegram_id(
    x_telegram_init_data: Annotated[
        str | None,
        Header(),
    ] = None,
) -> int:
    """
    Проверяет подпись Telegram Mini App initData
    и возвращает подтверждённый Telegram ID пользователя.
    """

    if not x_telegram_init_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Данные авторизации Telegram не переданы.",
        )

    try:
        init_data = safe_parse_webapp_init_data(
            token=BOT_TOKEN,
            init_data=x_telegram_init_data,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Недействительные данные авторизации Telegram.",
        ) from error

    if init_data.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Пользователь Telegram не найден.",
        )

    auth_date = init_data.auth_date

    if auth_date.tzinfo is None:
        auth_date = auth_date.replace(
            tzinfo=timezone.utc,
        )

    current_time = datetime.now(timezone.utc)

    if auth_date > current_time + ALLOWED_CLOCK_SKEW:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Некорректное время авторизации Telegram.",
        )

    if current_time - auth_date > MAX_INIT_DATA_AGE:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=(
                "Сессия Telegram устарела. "
                "Закройте и снова откройте приложение."
            ),
        )

    return init_data.user.id