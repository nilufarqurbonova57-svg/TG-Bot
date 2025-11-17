from aiogram.fsm.state import State, StatesGroup


class IshJoyKerakState(StatesGroup):
    Ism_familiya = State()
    yosh = State()
    texnologiya = State()
    aloqa = State()
    hudud = State()
    narx = State()
    kasb = State()
    murojaat_vaqti = State()
    maqsad = State()