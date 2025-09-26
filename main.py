from aiogram import Bot, Dispatcher
from database import *

import logging
import asyncio

dp = Dispatcher()

async def main():
    bot = Bot(env.str("TOKEN"))
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    logging.basicConfig(level=logging.INFO)
