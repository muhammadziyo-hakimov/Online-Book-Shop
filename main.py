from aiogram import Bot, Dispatcher
from database import *
from commands import *

import logging
import asyncio

dp = Dispatcher()

async def main():
    bot = Bot(env.str("TOKEN"))
    dp.include_router(u_router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())










