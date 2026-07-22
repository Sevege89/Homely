from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import ADMIN_MENU_BUTTON
from app.keyboards.admin_menu_keyboard import (
    get_admin_category_dishes_keyboard,
    get_admin_menu_categories_keyboard,
)
from app.screens.admin.category import AdminCategoryScreen
from app.screens.admin.dish import AdminDishScreen
from app.services.admin_service import AdminService
from app.services.category_service import CategoryService
from app.services.dish_service import DishService

router = Router()


@router.message(F.text == ADMIN_MENU_BUTTON)
async def open_admin_menu(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к панели управления")
        return

    # Отменяем незавершённое добавление или редактирование.
    await state.clear()

    await show_admin_menu(message)


@router.callback_query(F.data == "admin_menu")
async def open_admin_menu_callback(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()
    await state.clear()

    if callback.message:
        await show_admin_menu_callback(callback)


@router.callback_query(F.data.startswith("admin_menu_category:"))
async def open_admin_menu_category(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()
    await state.clear()

    category_id = int(callback.data.split(":")[1])

    category_service = CategoryService()
    dish_service = DishService()

    category = await category_service.get_by_id(category_id)

    if category is None:
        if callback.message:
            await callback.message.edit_text("Категория не найдена.")
        return

    dishes = await dish_service.get_by_category_id(category.id)
    category_title = f"{category.emoji} {category.name}".strip()

    if callback.message:
        await callback.message.edit_text(
            text=(f"<b>{category_title}</b>\n\nВыберите блюдо или действие:"),
            reply_markup=get_admin_category_dishes_keyboard(
                category=category,
                dishes=dishes,
            ),
            parse_mode="HTML",
        )


@router.callback_query(F.data.startswith("admin_menu_dish:"))
async def open_admin_menu_dish(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()
    await state.clear()

    _, dish_id, category_id = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    if callback.message:
        await callback.message.edit_text(
            text=AdminDishScreen.build_text(dish),
            reply_markup=AdminDishScreen.build_keyboard(
                dish=dish,
                category_id=category_id,
            ),
            parse_mode="HTML",
        )


@router.callback_query(F.data.startswith("admin_category_settings:"))
async def open_category_settings(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()
    await state.clear()

    category_id = int(callback.data.split(":")[1])

    category_service = CategoryService()
    category = await category_service.get_by_id(category_id)

    if category is None:
        if callback.message:
            await callback.message.edit_text("Категория не найдена.")
        return

    dishes_count = await category_service.get_dishes_count(category.id)

    if callback.message:
        await callback.message.edit_text(
            text=AdminCategoryScreen.build_text(
                category=category,
                dishes_count=dishes_count,
            ),
            reply_markup=AdminCategoryScreen.build_keyboard(category),
            parse_mode="HTML",
        )


@router.callback_query(F.data == "admin_create_category")
async def create_category_stub(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await state.clear()

    await callback.answer(
        "Создание категории пока доступно через старый раздел категорий",
        show_alert=True,
    )


async def show_admin_menu(message: Message) -> None:
    category_service = CategoryService()
    dish_service = DishService()

    categories = await category_service.get_all()
    dishes_count_by_category: dict[int, int] = {}

    for category in categories:
        dishes = await dish_service.get_by_category_id(category.id)
        dishes_count_by_category[category.id] = len(dishes)

    await message.answer(
        "🍽 Управление меню\n\nВыберите раздел меню:",
        reply_markup=get_admin_menu_categories_keyboard(
            categories=categories,
            dishes_count_by_category=dishes_count_by_category,
        ),
    )


async def show_admin_menu_callback(callback: CallbackQuery) -> None:
    category_service = CategoryService()
    dish_service = DishService()

    categories = await category_service.get_all()
    dishes_count_by_category: dict[int, int] = {}

    for category in categories:
        dishes = await dish_service.get_by_category_id(category.id)
        dishes_count_by_category[category.id] = len(dishes)

    if callback.message:
        await callback.message.edit_text(
            "🍽 Управление меню\n\nВыберите раздел меню:",
            reply_markup=get_admin_menu_categories_keyboard(
                categories=categories,
                dishes_count_by_category=dishes_count_by_category,
            ),
        )
