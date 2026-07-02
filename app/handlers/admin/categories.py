from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import ADMIN_CATEGORIES_BUTTON
from app.keyboards.admin import get_admin_keyboard
from app.keyboards.admin_category_manage_keyboard import (
    get_admin_categories_keyboard,
    get_confirm_delete_category_keyboard,
)
from app.services.admin_service import AdminService
from app.services.category_service import CategoryService
from app.states.admin_category import AddCategoryState

router = Router()


@router.message(F.text == ADMIN_CATEGORIES_BUTTON)
async def open_categories_admin(message: Message) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к админ-панели")
        return

    category_service = CategoryService()
    categories = await category_service.get_all()

    await message.answer(
        "📂 Категории\n\nВыберите действие:",
        reply_markup=get_admin_categories_keyboard(categories),
    )


@router.callback_query(F.data == "admin_add_category")
async def start_add_category(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    await state.clear()
    await state.set_state(AddCategoryState.name)

    if callback.message:
        await callback.message.answer("Введите название категории:")


@router.message(AddCategoryState.name)
async def add_category_name(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите название текстом.")
        return

    await state.update_data(name=message.text.strip())
    await state.set_state(AddCategoryState.emoji)

    await message.answer("Введите эмодзи категории.\n\n" "Например: 🍔")


@router.message(AddCategoryState.emoji)
async def add_category_emoji(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите эмодзи текстом.")
        return

    emoji = message.text.strip()

    if len(emoji) > 10:
        await message.answer("Эмодзи слишком длинный. Введите один эмодзи.")
        return

    data = await state.get_data()

    category_service = CategoryService()
    category = await category_service.create(
        name=data["name"],
        emoji=emoji,
    )

    await state.clear()

    categories = await category_service.get_all()

    await message.answer(
        "✅ Категория добавлена!\n\n" f"{category.emoji} {category.name}",
        reply_markup=get_admin_keyboard(),
    )

    await message.answer(
        "📂 Категории\n\nВыберите действие:",
        reply_markup=get_admin_categories_keyboard(categories),
    )


@router.callback_query(F.data.startswith("admin_delete_category:"))
async def ask_delete_category(callback: CallbackQuery) -> None:
    await callback.answer()

    category_id = int(callback.data.split(":")[1])

    category_service = CategoryService()
    category = await category_service.get_by_id(category_id)

    if category is None:
        if callback.message:
            await callback.message.edit_text("Категория уже не найдена.")
        return

    can_delete = await category_service.can_delete(category_id)

    if not can_delete:
        if callback.message:
            await callback.message.edit_text(
                "❌ Категорию нельзя удалить.\n\n"
                f"{category.emoji} {category.name}\n\n"
                "В этой категории есть блюда. Сначала удали блюда из категории.",
            )
        return

    if callback.message:
        await callback.message.edit_text(
            "Удалить категорию?\n\n" f"{category.emoji} {category.name}",
            reply_markup=get_confirm_delete_category_keyboard(category.id),
        )


@router.callback_query(F.data == "admin_cancel_delete_category")
async def cancel_delete_category(callback: CallbackQuery) -> None:
    await callback.answer("Удаление отменено")

    category_service = CategoryService()
    categories = await category_service.get_all()

    if callback.message:
        await callback.message.edit_text(
            "📂 Категории\n\nВыберите действие:",
            reply_markup=get_admin_categories_keyboard(categories),
        )


@router.callback_query(F.data.startswith("admin_confirm_delete_category:"))
async def confirm_delete_category(callback: CallbackQuery) -> None:
    await callback.answer()

    category_id = int(callback.data.split(":")[1])

    category_service = CategoryService()
    deleted = await category_service.delete_by_id(category_id)

    categories = await category_service.get_all()

    if callback.message:
        if not deleted:
            await callback.message.edit_text("Категория уже была удалена.")
            return

        await callback.message.edit_text(
            "✅ Категория удалена.\n\n" "📂 Категории\n\n" "Выберите действие:",
            reply_markup=get_admin_categories_keyboard(categories),
        )
