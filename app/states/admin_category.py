from aiogram.fsm.state import State, StatesGroup


class AddCategoryState(StatesGroup):
    name = State()
    emoji = State()


class EditCategoryState(StatesGroup):
    name = State()
    icon = State()
