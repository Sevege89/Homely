from aiogram.fsm.state import State, StatesGroup


class AddDishState(StatesGroup):
    name = State()
    description = State()
    price = State()
    category = State()
    photo = State()


class EditDishState(StatesGroup):
    name = State()
    description = State()
    price = State()
    photo = State()
    category = State()
