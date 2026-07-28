from fastapi import APIRouter

from app.services.dish_service import DishService

router = APIRouter(
    prefix="/dishes",
    tags=["Dishes"],
)


@router.get("/{category_id}")
async def get_dishes(category_id: int) -> list[dict]:
    """Возвращает блюда выбранной категории."""

    service = DishService()

    dishes = await service.get_by_category_id(category_id)

    return [
        {
            "id": dish.id,
            "name": dish.name,
            "description": dish.description,
            "price": dish.price,
            "photo": dish.photo,
            "category_id": dish.category_id,
        }
        for dish in dishes
    ]