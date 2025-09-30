from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

class Register(StatesGroup):
    name = State()
    phone = State()


class Search(StatesGroup):
    s_by = State()
    text = State()