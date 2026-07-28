import aiohttp
from fastapi import APIRouter, HTTPException, Response, status

from app.services.dish_service import DishService
from config import BOT_TOKEN

router = APIRouter(
    prefix="/dish-images",
    tags=["Dish images"],
)


@router.get("/{dish_id}")
async def get_dish_image(dish_id: int) -> Response:
    """Возвращает фотографию блюда по Telegram file_id."""

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Блюдо не найдено",
        )

    if not dish.photo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="У блюда нет фотографии",
        )

    get_file_url = f"https://api.telegram.org/bot{BOT_TOKEN}/getFile"

    async with aiohttp.ClientSession() as session:
        async with session.get(
            get_file_url,
            params={"file_id": dish.photo},
        ) as response:
            if response.status != 200:
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY,
                    detail="Не удалось получить информацию о фотографии",
                )

            payload = await response.json()

        if not payload.get("ok"):
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="Telegram не вернул фотографию",
            )

        file_path = payload["result"].get("file_path")

        if not file_path:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="Telegram не вернул путь к фотографии",
            )

        download_url = (
            f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_path}"
        )

        async with session.get(download_url) as image_response:
            if image_response.status != 200:
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY,
                    detail="Не удалось загрузить фотографию",
                )

            image_content = await image_response.read()
            content_type = image_response.headers.get(
                "Content-Type",
                "image/jpeg",
            )

    return Response(
        content=image_content,
        media_type=content_type,
        headers={
            "Cache-Control": "public, max-age=3600",
        },
    )