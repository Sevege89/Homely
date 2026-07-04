from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import ADMIN_CATEGORIES_BUTTON
from app.keyboards.admin import get_admin_keyboard
from app.keyboards.admin_category_manage_keyboard import (
    get_admin_categories_keyboard,
    get_confirm_delete_category_keyboard,
)
from app.screens.admin.category import AdminCategoryScreen
from app.services.admin_service import AdminService
from app.services.category_service import CategoryService
from app.states.admin_category import AddCategoryState, EditCategoryState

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


@router.callback_query(F.data.startswith("admin_edit_category_name:"))
async def start_edit_category_name(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    category_id = int(callback.data.split(":")[1])

    category_service = CategoryService()
    category = await category_service.get_by_id(category_id)

    if category is None:
        if callback.message:
            await callback.message.edit_text("Категория не найдена.")
        return

    await state.clear()
    await state.set_state(EditCategoryState.name)
    await state.update_data(category_id=category_id)

    if callback.message:
        await callback.message.edit_text(
            f"✏️ Текущее название:\n\n"
            f"<b>{category.name}</b>\n\n"
            "Введите новое название:",
            reply_markup=AdminCategoryScreen.build_cancel_keyboard(category_id),
            parse_mode="HTML",
        )


@router.message(EditCategoryState.name)
async def finish_edit_category_name(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите название текстом.")
        return

    data = await state.get_data()
    category_id = data["category_id"]

    category_service = CategoryService()
    category = await category_service.update_name(
        category_id=category_id,
        name=message.text.strip(),
    )

    await state.clear()

    if category is None:
        await message.answer("Категория не найдена.")
        return

    dishes_count = await category_service.get_dishes_count(category.id)

    await message.answer("✅ Название категории обновлено.")

    await message.answer(
        text=AdminCategoryScreen.build_text(
            category=category,
            dishes_count=dishes_count,
        ),
        reply_markup=AdminCategoryScreen.build_keyboard(category),
        parse_mode="HTML",
    )


@router.callback_query(F.data.startswith("admin_edit_category_icon:"))
async def start_edit_category_icon(callback: CallbackQuery) -> None:
    await callback.answer()

    category_id = int(callback.data.split(":")[1])

    if callback.message:
        await callback.message.edit_text(
            "😀 Выберите иконку категории:",
            reply_markup=AdminCategoryScreen.build_icon_keyboard(category_id),
        )


@router.callback_query(F.data.startswith("admin_set_category_icon:"))
async def set_category_icon(callback: CallbackQuery) -> None:
    await callback.answer()

    _, category_id, icon = callback.data.split(":")
    category_id = int(category_id)

    if icon == "none":
        icon = ""

    category_service = CategoryService()
    category = await category_service.update_emoji(
        category_id=category_id,
        emoji=icon,
    )

    if category is None:
        if callback.message:
            await callback.message.edit_text("Категория не найдена.")
        return

    dishes_count = await category_service.get_dishes_count(category.id)

    if callback.message:
        await callback.message.edit_text(
            text="✅ Иконка обновлена.\n\n"
            + AdminCategoryScreen.build_text(
                category=category,
                dishes_count=dishes_count,
            ),
            reply_markup=AdminCategoryScreen.build_keyboard(category),
            parse_mode="HTML",
        )


@router.callback_query(F.data.startswith("admin_custom_category_icon:"))
async def start_custom_category_icon(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    category_id = int(callback.data.split(":")[1])

    await state.clear()
    await state.set_state(EditCategoryState.icon)
    await state.update_data(category_id=category_id)

    if callback.message:
        await callback.message.edit_text(
            "⌨️ Введите свою иконку категории.\n\n" "Например: 🍔",
            reply_markup=AdminCategoryScreen.build_cancel_keyboard(category_id),
        )


@router.message(EditCategoryState.icon)
async def finish_custom_category_icon(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите иконку текстом.")
        return

    icon = message.text.strip()

    if len(icon) > 10:
        await message.answer("Иконка слишком длинная. Введите один эмодзи.")
        return

    if icon.isalnum():
        await message.answer(
            "Нужно ввести именно эмодзи, а не буквы или цифры.\n\n" "Например: 🍔"
        )
        return

    data = await state.get_data()
    category_id = data["category_id"]

    category_service = CategoryService()
    category = await category_service.update_emoji(
        category_id=category_id,
        emoji=icon,
    )

    await state.clear()

    if category is None:
        await message.answer("Категория не найдена.")
        return

    dishes_count = await category_service.get_dishes_count(category.id)

    await message.answer("✅ Иконка обновлена.")

    await message.answer(
        text=AdminCategoryScreen.build_text(
            category=category,
            dishes_count=dishes_count,
        ),
        reply_markup=AdminCategoryScreen.build_keyboard(category),
        parse_mode="HTML",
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
        dishes_count = await category_service.get_dishes_count(category_id)

        if callback.message:
            await callback.message.edit_text(
                "❌ Категорию нельзя удалить.\n\n"
                f"{category.emoji} {category.name}\n\n"
                f"В этой категории есть блюда: {dishes_count}.\n"
                "Сначала удали блюда из категории.",
                reply_markup=AdminCategoryScreen.build_keyboard(category),
            )
        return

    if callback.message:
        await callback.message.edit_text(
            "⚠️ Удалить категорию?\n\n"
            f"{category.emoji} {category.name}\n\n"
            "Действие необратимо.",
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
