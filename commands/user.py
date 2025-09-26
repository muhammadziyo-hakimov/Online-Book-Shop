from aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from text_buttons import start, reg_kb, reg_name, reg_phone, ReplyKeyboardRemove
from states import Register, FSMContext

u_router = Router()

@u_router.message(CommandStart)
async def start_c(m:Message):
    
    await m.answer(text=start, reply_markup=reg_kb)



@u_router.message(F.text == "Ro'yhatdan o'tish")
async def start_reg(m:Message, state:FSMContext):
    await state.set_state(Register.name)
    await m.delete()
    await m.answer(text=reg_name, reply_markup=ReplyKeyboardRemove())


