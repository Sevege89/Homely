from fastapi import APIRouter

from app.services.category_service import CategoryService

router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


@router.get("/")
async def get_categories() -> list[dict]:
    """Возвращает список категорий."""

    service = CategoryService()

    categories = await service.get_all()

    return [
        {
            "id": category.id,
            "name": category.name,
            "emoji": category.emoji,
            "callback_data": category.callback_data,
        }
        for category in categories
    ]