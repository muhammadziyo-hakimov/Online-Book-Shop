from aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from text_buttons import *
from states import Register, FSMContext
from checkers import validate_name, validate_phone

u_router = Router()

@u_router.message(CommandStart())
async def start_c(m:Message):
    
    await m.answer(text=start, reply_markup=reg_kb)


@u_router.message(F.text == "Ro'yhatdan o'tish")
async def start_reg(m:Message, state:FSMContext):
    await state.set_state(Register.name)
    await m.delete()

    await m.answer(text=reg_name, reply_markup=ReplyKeyboardRemove())


@u_router.message(Register.name)
async def get_name(m:Message, state:FSMContext):
    if validate_name(m.text):
        await state.update_data(name = m.text)
        await state.set_state(Register.phone)
        await m.answer(text=reg_phone, reply_markup=phone_kb)
    else:
        await m.answer(text="Iltimos, to'g'ri formatda kiriting: ")

    

    

@u_router.message(Register.phone)
async def get_phone(m:Message, state:FSMContext):
    ph = None
    if m.contact:
        ph = m.contact.phone_number
    else:
        if validate_phone(m.text):
            ph = m.text
        else:
            await m.answer(text="Iltimos, to'g'ri formatda kiriting: ", reply_markup=reg_phone)
    if ph:
        await state.update_data(phone=ph)
        await state.clear()
        await m.answer(text=end_reg, reply_markup=ReplyKeyboardRemove())


