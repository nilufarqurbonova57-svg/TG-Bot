import logging
from asyncio import run
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums.parse_mode import ParseMode

from handlers.start import start_router
from handlers.help import help_router
from handlers.ish_joyi import ish_joy_route



API_TOKEN = "ma senga"
bot = Bot(
    token=API_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    
    )
dp = Dispatcher()
 



async def main():

    dp.include_router(start_router)
    dp.include_router(help_router)
    dp.include_router(ish_joy_route)
    await dp.start_polling(bot)

    
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run(main())