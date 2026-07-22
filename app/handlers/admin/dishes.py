from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.constants.buttons import ADD_DISH_BUTTON, DISH_LIST_BUTTON
from app.keyboards.admin import get_admin_keyboard
from app.keyboards.admin_category_keyboard import get_admin_category_keyboard
from app.keyboards.admin_dish_category_keyboard import (
    get_dish_category_keyboard,
)
from app.keyboards.admin_dish_keyboard import (
    get_admin_dishes_keyboard,
    get_confirm_delete_dish_keyboard,
)
from app.keyboards.admin_menu_keyboard import (
    get_admin_category_dishes_keyboard,
)
from app.screens.admin.dish import AdminDishScreen
from app.services.admin_service import AdminService
from app.services.category_service import CategoryService
from app.services.dish_service import DishService
from app.states.admin_dish import AddDishState, EditDishState

router = Router()


# ============================================================
# СТАРЫЙ ОБЩИЙ СПИСОК БЛЮД
# Пока оставляем для совместимости
# ============================================================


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


# ============================================================
# РЕДАКТИРОВАНИЕ НАЗВАНИЯ
# ============================================================


@router.callback_query(F.data.startswith("admin_edit_dish_name:"))
async def start_edit_dish_name(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    _, dish_id, category_id = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    await state.clear()
    await state.set_state(EditDishState.name)
    await state.update_data(
        dish_id=dish_id,
        category_id=category_id,
    )

    if callback.message:
        await callback.message.edit_text(
            f"✏️ Текущее название:\n\n<b>{dish.name}</b>\n\nВведите новое название:",
            reply_markup=AdminDishScreen.build_cancel_keyboard(
                dish_id=dish_id,
                category_id=category_id,
            ),
            parse_mode="HTML",
        )


@router.message(EditDishState.name)
async def finish_edit_dish_name(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите название текстом.")
        return

    name = message.text.strip()

    if not name:
        await message.answer("Название не может быть пустым.")
        return

    data = await state.get_data()

    dish_id = data["dish_id"]
    category_id = data["category_id"]

    dish_service = DishService()
    dish = await dish_service.update_name(
        dish_id=dish_id,
        name=name,
    )

    await state.clear()

    if dish is None:
        await message.answer("Блюдо не найдено.")
        return

    await message.answer("✅ Название обновлено.")

    await message.answer(
        text=AdminDishScreen.build_text(dish),
        reply_markup=AdminDishScreen.build_keyboard(
            dish=dish,
            category_id=category_id,
        ),
        parse_mode="HTML",
    )


# ============================================================
# РЕДАКТИРОВАНИЕ ОПИСАНИЯ
# ============================================================


@router.callback_query(F.data.startswith("admin_edit_dish_description:"))
async def start_edit_dish_description(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    _, dish_id, category_id = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    await state.clear()
    await state.set_state(EditDishState.description)
    await state.update_data(
        dish_id=dish_id,
        category_id=category_id,
    )

    if callback.message:
        await callback.message.edit_text(
            f"📝 Текущее описание:\n\n{dish.description}\n\nВведите новое описание:",
            reply_markup=AdminDishScreen.build_cancel_keyboard(
                dish_id=dish_id,
                category_id=category_id,
            ),
        )


@router.message(EditDishState.description)
async def finish_edit_dish_description(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите описание текстом.")
        return

    description = message.text.strip()

    if not description:
        await message.answer("Описание не может быть пустым.")
        return

    data = await state.get_data()

    dish_id = data["dish_id"]
    category_id = data["category_id"]

    dish_service = DishService()
    dish = await dish_service.update_description(
        dish_id=dish_id,
        description=description,
    )

    await state.clear()

    if dish is None:
        await message.answer("Блюдо не найдено.")
        return

    await message.answer("✅ Описание обновлено.")

    await message.answer(
        text=AdminDishScreen.build_text(dish),
        reply_markup=AdminDishScreen.build_keyboard(
            dish=dish,
            category_id=category_id,
        ),
        parse_mode="HTML",
    )


# ============================================================
# РЕДАКТИРОВАНИЕ ЦЕНЫ
# ============================================================


@router.callback_query(F.data.startswith("admin_edit_dish_price:"))
async def start_edit_dish_price(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    _, dish_id, category_id = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    formatted_price = f"{dish.price:,}".replace(",", " ")

    await state.clear()
    await state.set_state(EditDishState.price)
    await state.update_data(
        dish_id=dish_id,
        category_id=category_id,
    )

    if callback.message:
        await callback.message.edit_text(
            "💰 Текущая цена:\n\n"
            f"<b>{formatted_price} ₫</b>\n\n"
            "Введите новую цену числом.\n\n"
            "Например: 120000",
            reply_markup=AdminDishScreen.build_cancel_keyboard(
                dish_id=dish_id,
                category_id=category_id,
            ),
            parse_mode="HTML",
        )


@router.message(EditDishState.price)
async def finish_edit_dish_price(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите цену числом.")
        return

    raw_price = message.text.strip().replace(" ", "")

    if not raw_price.isdigit():
        await message.answer("Цена должна быть числом.\n\nНапример: 120000")
        return

    price = int(raw_price)

    if price <= 0:
        await message.answer("Цена должна быть больше нуля.")
        return

    data = await state.get_data()

    dish_id = data["dish_id"]
    category_id = data["category_id"]

    dish_service = DishService()
    dish = await dish_service.update_price(
        dish_id=dish_id,
        price=price,
    )

    await state.clear()

    if dish is None:
        await message.answer("Блюдо не найдено.")
        return

    await message.answer("✅ Цена обновлена.")

    await message.answer(
        text=AdminDishScreen.build_text(dish),
        reply_markup=AdminDishScreen.build_keyboard(
            dish=dish,
            category_id=category_id,
        ),
        parse_mode="HTML",
    )


# ============================================================
# РЕДАКТИРОВАНИЕ ФОТО
# ============================================================


@router.callback_query(F.data.startswith("admin_edit_dish_photo:"))
async def start_edit_dish_photo(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    _, dish_id, category_id = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    await state.clear()
    await state.set_state(EditDishState.photo)
    await state.update_data(
        dish_id=dish_id,
        category_id=category_id,
    )

    if callback.message:
        await callback.message.edit_text(
            "📷 Отправьте новое фото блюда.",
            reply_markup=AdminDishScreen.build_photo_keyboard(
                dish_id=dish_id,
                category_id=category_id,
            ),
        )


@router.message(EditDishState.photo)
async def finish_edit_dish_photo(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.photo:
        await message.answer("Отправьте именно фотографию блюда.")
        return

    data = await state.get_data()

    dish_id = data["dish_id"]
    category_id = data["category_id"]

    photo_file_id = message.photo[-1].file_id

    dish_service = DishService()
    dish = await dish_service.update_photo(
        dish_id=dish_id,
        photo=photo_file_id,
    )

    await state.clear()

    if dish is None:
        await message.answer("Блюдо не найдено.")
        return

    await message.answer("✅ Фото обновлено.")

    await message.answer(
        text=AdminDishScreen.build_text(dish),
        reply_markup=AdminDishScreen.build_keyboard(
            dish=dish,
            category_id=category_id,
        ),
        parse_mode="HTML",
    )


@router.callback_query(F.data.startswith("admin_remove_dish_photo:"))
async def remove_dish_photo(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    _, dish_id, category_id = callback.data.split(":")

    dish_id = int(dish_id)
    category_id = int(category_id)

    await state.clear()

    dish_service = DishService()
    dish = await dish_service.update_photo(
        dish_id=dish_id,
        photo=None,
    )

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    if callback.message:
        await callback.message.edit_text(
            text=("✅ Фото удалено.\n\n" + AdminDishScreen.build_text(dish)),
            reply_markup=AdminDishScreen.build_keyboard(
                dish=dish,
                category_id=category_id,
            ),
            parse_mode="HTML",
        )


# ============================================================
# ИЗМЕНЕНИЕ КАТЕГОРИИ БЛЮДА
# ============================================================


@router.callback_query(F.data.startswith("admin_edit_dish_category:"))
async def start_edit_dish_category(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()
    await state.clear()

    _, dish_id, current_category_id = callback.data.split(":")

    dish_id = int(dish_id)
    current_category_id = int(current_category_id)

    dish_service = DishService()
    category_service = CategoryService()

    dish = await dish_service.get_by_id(dish_id)
    categories = await category_service.get_all()

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    if not categories:
        if callback.message:
            await callback.message.edit_text("Нет доступных категорий.")
        return

    if callback.message:
        await callback.message.edit_text(
            "📂 Выберите новую категорию блюда:",
            reply_markup=get_dish_category_keyboard(
                categories=categories,
                dish_id=dish_id,
                current_category_id=current_category_id,
            ),
        )


@router.callback_query(F.data.startswith("admin_set_dish_category:"))
async def set_dish_category(callback: CallbackQuery) -> None:
    await callback.answer()

    parts = callback.data.split(":")

    dish_id = int(parts[1])
    old_category_id = int(parts[2])
    new_category_id = int(parts[3])

    dish_service = DishService()
    category_service = CategoryService()

    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    if new_category_id == old_category_id:
        if callback.message:
            await callback.message.edit_text(
                text=AdminDishScreen.build_text(dish),
                reply_markup=AdminDishScreen.build_keyboard(
                    dish=dish,
                    category_id=old_category_id,
                ),
                parse_mode="HTML",
            )
        return

    new_category = await category_service.get_by_id(new_category_id)

    if new_category is None:
        if callback.message:
            await callback.message.edit_text("Новая категория не найдена.")
        return

    updated_dish = await dish_service.update_category(
        dish_id=dish_id,
        category_id=new_category_id,
    )

    if updated_dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо не найдено.")
        return

    category_title = f"{new_category.emoji} {new_category.name}".strip()

    if callback.message:
        await callback.message.edit_text(
            text=(
                "✅ Категория блюда обновлена.\n\n"
                f"Новая категория: <b>{category_title}</b>\n\n"
                + AdminDishScreen.build_text(updated_dish)
            ),
            reply_markup=AdminDishScreen.build_keyboard(
                dish=updated_dish,
                category_id=new_category_id,
            ),
            parse_mode="HTML",
        )


# ============================================================
# ОТМЕНА РЕДАКТИРОВАНИЯ
# ============================================================


@router.callback_query(F.data.startswith("admin_cancel_edit_dish:"))
async def cancel_edit_dish(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer("Отменено")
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


# ============================================================
# УДАЛЕНИЕ БЛЮДА
# ============================================================


@router.callback_query(F.data.startswith("admin_delete_dish:"))
async def ask_delete_dish(callback: CallbackQuery) -> None:
    await callback.answer()

    parts = callback.data.split(":")

    dish_id = int(parts[1])
    category_id = int(parts[2]) if len(parts) > 2 else None

    dish_service = DishService()
    dish = await dish_service.get_by_id(dish_id)

    if dish is None:
        if callback.message:
            await callback.message.edit_text("Блюдо уже не найдено.")
        return

    if callback.message:
        await callback.message.edit_text(
            (
                "⚠️ Удалить блюдо?\n\n"
                f"🍽 {dish.name}\n"
                f"💰 {dish.price:,} ₫\n\n"
                "Действие необратимо."
            ).replace(",", " "),
            reply_markup=get_confirm_delete_dish_keyboard(
                dish_id=dish.id,
                category_id=category_id,
            ),
        )


@router.callback_query(F.data.startswith("admin_cancel_delete_dish"))
async def cancel_delete_dish(callback: CallbackQuery) -> None:
    await callback.answer("Удаление отменено")

    parts = callback.data.split(":")

    if len(parts) == 3:
        dish_id = int(parts[1])
        category_id = int(parts[2])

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

        return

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

    parts = callback.data.split(":")

    dish_id = int(parts[1])
    category_id = int(parts[2]) if len(parts) > 2 else None

    dish_service = DishService()
    deleted = await dish_service.delete_by_id(dish_id)

    if not callback.message:
        return

    if not deleted:
        await callback.message.edit_text("Блюдо уже было удалено.")
        return

    if category_id is not None:
        await show_category_dishes_after_delete(
            callback=callback,
            category_id=category_id,
        )
        return

    dishes = await dish_service.get_all()

    if not dishes:
        await callback.message.edit_text("✅ Блюдо удалено.\n\n📋 Список блюд пуст.")
        return

    await callback.message.edit_text(
        "✅ Блюдо удалено.\n\n📋 Список блюд\n\nНажмите на блюдо, чтобы удалить его:",
        reply_markup=get_admin_dishes_keyboard(dishes),
    )


async def show_category_dishes_after_delete(
    callback: CallbackQuery,
    category_id: int,
) -> None:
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
            "✅ Блюдо удалено.\n\n"
            f"<b>{category_title}</b>\n\n"
            "Выберите блюдо или действие:",
            reply_markup=get_admin_category_dishes_keyboard(
                category=category,
                dishes=dishes,
            ),
            parse_mode="HTML",
        )


# ============================================================
# ДОБАВЛЕНИЕ БЛЮДА СРАЗУ В ВЫБРАННУЮ КАТЕГОРИЮ
# ============================================================


@router.callback_query(F.data.startswith("admin_add_dish_to_category:"))
async def start_add_dish_to_category(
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
    await state.set_state(AddDishState.name)
    await state.update_data(category_id=category_id)

    category_title = f"{category.emoji} {category.name}".strip()

    if callback.message:
        await callback.message.answer(
            "➕ Добавление блюда\n\n"
            f"Категория: <b>{category_title}</b>\n\n"
            "Введите название блюда:",
            parse_mode="HTML",
        )


# ============================================================
# ОБЫЧНОЕ ДОБАВЛЕНИЕ БЛЮДА ИЗ СТАРОЙ КНОПКИ
# ============================================================


@router.message(F.text == ADD_DISH_BUTTON)
async def start_add_dish(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.from_user:
        return

    if not AdminService.is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к админ-панели")
        return

    await state.clear()
    await state.set_state(AddDishState.name)

    await message.answer("➕ Добавление блюда\n\nВведите название блюда:")


@router.message(AddDishState.name)
async def add_dish_name(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите название текстом.")
        return

    name = message.text.strip()

    if not name:
        await message.answer("Название не может быть пустым.")
        return

    await state.update_data(name=name)
    await state.set_state(AddDishState.description)

    await message.answer("Введите описание блюда:")


@router.message(AddDishState.description)
async def add_dish_description(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите описание текстом.")
        return

    description = message.text.strip()

    if not description:
        await message.answer("Описание не может быть пустым.")
        return

    await state.update_data(description=description)
    await state.set_state(AddDishState.price)

    await message.answer("Введите цену блюда числом.\n\nНапример: 120000")


@router.message(AddDishState.price)
async def add_dish_price(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text:
        await message.answer("Введите цену числом.")
        return

    raw_price = message.text.strip().replace(" ", "")

    if not raw_price.isdigit():
        await message.answer("Цена должна быть числом.\n\nНапример: 120000")
        return

    price = int(raw_price)

    if price <= 0:
        await message.answer("Цена должна быть больше нуля.")
        return

    await state.update_data(price=price)

    data = await state.get_data()
    selected_category_id = data.get("category_id")

    if selected_category_id is not None:
        await state.set_state(AddDishState.photo)

        await message.answer(
            "Отправьте фото блюда.\n\nЕсли фото пока нет, напишите: нет"
        )
        return

    await state.set_state(AddDishState.category)

    category_service = CategoryService()
    categories = await category_service.get_all()

    if not categories:
        await state.clear()
        await message.answer("Сначала нужно создать хотя бы одну категорию.")
        return

    await message.answer(
        "Выберите категорию блюда:",
        reply_markup=get_admin_category_keyboard(categories),
    )


@router.callback_query(
    AddDishState.category,
    F.data.startswith("admin_select_category:"),
)
async def add_dish_category(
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

    await state.update_data(category_id=category_id)
    await state.set_state(AddDishState.photo)

    if callback.message:
        await callback.message.answer(
            "Отправьте фото блюда.\n\nЕсли фото пока нет, напишите: нет"
        )


@router.message(AddDishState.photo)
async def add_dish_photo(
    message: Message,
    state: FSMContext,
) -> None:
    photo_file_id: str | None

    if message.photo:
        photo_file_id = message.photo[-1].file_id
    elif message.text and message.text.lower().strip() in {"нет", "no"}:
        photo_file_id = None
    else:
        await message.answer("Отправьте фото блюда или напишите: нет")
        return

    data = await state.get_data()

    required_fields = {
        "name",
        "description",
        "price",
        "category_id",
    }

    if not required_fields.issubset(data):
        await state.clear()
        await message.answer(
            "Не удалось получить все данные блюда. Начните добавление заново."
        )
        return

    dish_service = DishService()
    category_service = CategoryService()

    dish = await dish_service.create(
        name=data["name"],
        description=data["description"],
        price=data["price"],
        category_id=data["category_id"],
        photo=photo_file_id,
    )

    category = await category_service.get_by_id(data["category_id"])

    await state.clear()

    formatted_price = f"{dish.price:,}".replace(",", " ")

    await message.answer(
        "✅ Блюдо успешно добавлено!\n\n"
        f"🍽 {dish.name}\n"
        f"💬 {dish.description}\n"
        f"💰 {formatted_price} ₫",
        reply_markup=get_admin_keyboard(),
    )

    if category is None:
        return

    dishes = await dish_service.get_by_category_id(category.id)
    category_title = f"{category.emoji} {category.name}".strip()

    await message.answer(
        f"<b>{category_title}</b>\n\nВыберите блюдо или действие:",
        reply_markup=get_admin_category_dishes_keyboard(
            category=category,
            dishes=dishes,
        ),
        parse_mode="HTML",
    )
