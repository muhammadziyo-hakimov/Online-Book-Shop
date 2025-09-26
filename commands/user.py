from aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from text_buttons import start, reg_kb

u_router = Router()

@u_router.message(CommandStart)
async def start_c(m:Message):
    
    await m.answer(text=start, reply_markup=reg_kb)
