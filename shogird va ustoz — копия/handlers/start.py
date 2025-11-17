from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

start_router = Router()

@start_router.message(CommandStart())
async def start_cmd(msg: Message):
    data = f"""
<b>Assalom alaykum {msg.from_user.username}
UstozShogird kanalining rasmiy botiga xush kelibsiz! </b>

/help yordam buyrugi orqali nimalarga qodir ekanligimni bilib oling!
    
    """
    await msg.answer(data)