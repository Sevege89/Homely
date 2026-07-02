from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import (
    ADD_DISH_BUTTON,
    ADMIN_PANEL_BUTTON,
    BACK_TO_MENU_BUTTON,
    DISH_LIST_BUTTON,
)
from app.keyboards.admin import get_admin_keyboard
from app.keyboards.admin_category_keyboard import get_admin_category_keyboard
from app.keyboards.admin_dish_keyboard import (
    get_admin_dishes_keyboard,
    get_confirm_delete_dish_keyboard,
)
from app.keyboards.main_menu import main_menu
from app.services.admin_service import AdminService
from app.services.category_service import CategoryService
from app.services.dish_service import DishService
from app.states.admin_dish import AddDishState

router = Router()


@router.message(F.text == ADMIN_PANEL_BUTTON)
async def open_admin_panel(message: Message) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к админ-панели")
        return

    await message.answer(
        "👨‍🍳 Админ-панель\n\nВыберите действие:",
        reply_markup=get_admin_keyboard(),
    )


@router.message(F.text == BACK_TO_MENU_BUTTON)
async def back_to_main_menu(message: Message, state: FSMContext) -> None:
    await state.clear()

    await message.answer(
        "Главное меню",
        reply_markup=main_menu,
    )


@router.message(F.text == DISH_LIST_BUTTON)
async def show_dish_list(message: Message) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к админ-панели")
        return

    dish_service = DishService()
    dishes = await dish_service.get_all()

    if not dishes:
        await message.answer("📋 Список блюд пуст.")
        return

    await message.answer(
        "📋 Список блюд\n\nНажмите на блюдо, чтобы удалить его:",
        reply_markup=get_admin_dishes_keyboard(dishes),
    )


@router.callback_query(F.data == "admin_back_to_panel")
async def admin_back_to_panel(callback: CallbackQuery) -> None:
    await callback.answer()

    if callback.message:
        await callback.message.edit_text(
            "👨‍🍳 Админ-панель\n\nВыберите действие:",
        )


@router.callback_query(F.data.startswith("admin_delete_dish:"))
async def ask_delete_dish(callback: CallbackQuery) -> None:
    await callback.answer()

    dish_id = int(callback.data.split(":")[1])

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо уже не найдено.")
        return

    if callback.message:
        await callback.message.edit_text(
            f"Удалить блюдо?\n\n"
            f"🍽 {dish.name}\n"
            f"💰 {dish.price:,} ₫".replace(",", " "),
            reply_markup=get_confirm_delete_dish_keyboard(dish.id),
        )


@router.callback_query(F.data == "admin_cancel_delete_dish")
async def cancel_delete_dish(callback: CallbackQuery) -> None:
    await callback.answer("Удаление отменено")

    dish_service = DishService()
    dishes = await dish_service.get_all()

    if callback.message:
        await callback.message.edit_text(
            "📋 Список блюд\n\nНажмите на блюдо, чтобы удалить его:",
            reply_markup=get_admin_dishes_keyboard(dishes),
        )


@router.callback_query(F.data.startswith("admin_confirm_delete_dish:"))
async def confirm_delete_dish(callback: CallbackQuery) -> None:
    await callback.answer()

    dish_id = int(callback.data.split(":")[1])

    dish_service = DishService()
    deleted = await dish_service.delete_by_id(dish_id)

    dishes = await dish_service.get_all()

    if callback.message:
        if not deleted:
            await callback.message.edit_text("Блюдо уже было удалено.")
            return

        if not dishes:
            await callback.message.edit_text(
                "✅ Блюдо удалено.\n\n📋 Список блюд пуст."
            )
            return

        await callback.message.edit_text(
            "✅ Блюдо удалено.\n\n"
            "📋 Список блюд\n\n"
            "Нажмите на блюдо, чтобы удалить его:",
            reply_markup=get_admin_dishes_keyboard(dishes),
        )


@router.message(F.text == ADD_DISH_BUTTON)
async def start_add_dish(message: Message, state: FSMContext) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к админ-панели")
        return

    await state.clear()
    await state.set_state(AddDishState.name)

    await message.answer("➕ Добавление блюда\n\nВведите название блюда:")


@router.message(AddDishState.name)
async def add_dish_name(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введите название текстом.")
        return

    await state.update_data(name=message.text.strip())
    await state.set_state(AddDishState.description)

    await message.answer("Введите описание блюда:")


@router.message(AddDishState.description)
async def add_dish_description(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введите описание текстом.")
        return

    await state.update_data(description=message.text.strip())
    await state.set_state(AddDishState.price)

    await message.answer("Введите цену блюда числом.\n\nНапример: 120000")


@router.message(AddDishState.price)
async def add_dish_price(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введите цену числом.")
        return

    raw_price = message.text.strip().replace(" ", "")

    if not raw_price.isdigit():
        await message.answer("Цена должна быть числом.\n\nНапример: 120000")
        return

    await state.update_data(price=int(raw_price))
    await state.set_state(AddDishState.category)

    category_service = CategoryService()
    categories = await category_service.get_all()

    await message.answer(
        "Выберите категорию блюда:",
        reply_markup=get_admin_category_keyboard(categories),
    )


@router.callback_query(
    AddDishState.category,
    F.data.startswith("admin_select_category:"),
)
async def add_dish_category(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()

    category_id = int(callback.data.split(":")[1])

    await state.update_data(category_id=category_id)
    await state.set_state(AddDishState.photo)

    if callback.message:
        await callback.message.answer(
            "Отправьте фото блюда.\n\n" "Если фото пока нет, напишите: нет"
        )


@router.message(AddDishState.photo)
async def add_dish_photo(message: Message, state: FSMContext) -> None:
    photo_file_id: str | None = None

    if message.photo:
        photo_file_id = message.photo[-1].file_id
    elif message.text and message.text.lower().strip() in {"нет", "no"}:
        photo_file_id = None
    else:
        await message.answer("Отправьте фото блюда или напишите: нет")
        return

    data = await state.get_data()

    dish_service = DishService()

    dish = await dish_service.create(
        name=data["name"],
        description=data["description"],
        price=data["price"],
        category_id=data["category_id"],
        photo=photo_file_id,
    )

    await state.clear()

    formatted_price = f"{dish.price:,}".replace(",", " ")

    await message.answer(
        "✅ Блюдо успешно добавлено!\n\n"
        f"🍽 {dish.name}\n"
        f"💬 {dish.description}\n"
        f"💰 {formatted_price} ₫",
        reply_markup=get_admin_keyboard(),
    )
