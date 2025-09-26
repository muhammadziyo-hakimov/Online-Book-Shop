from aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from text_buttons import *
from states import Register, FSMContext
from checkers import validate_name, validate_phone


import json

def get_users():
    try:
        with open('users.json', 'r') as f:
            users = json.load(f)
    except:
        users = []
    
    return users

def add_user(users):
    with open('users.json', 'w') as f:
        json.dump(users, f, indent=4)

def ch_ids():
    c = []
    u = get_users()

    for i in u:
        c.append(i['chat_id'])
        
    return c

u_router = Router()

@u_router.message(CommandStart())
async def start_c(m:Message):
    if m.chat.id in ch_ids():
        await m.answer(text=start_wreg)
    else:
        await m.answer(text=start, reply_markup=reg_kb)


@u_router.message(F.text == "Ro'yhatdan o'tish")
async def start_reg(m:Message, state:FSMContext):
    if m.chat.id in ch_ids():
        await m.answer(text="Siz allaqachon ro'yhatdan o'tib bo'lgansiz!")
    else:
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
    u_name = None
    users = get_users()
    
    if m.from_user.username:
        u_name = m.from_user.username


    if m.contact:
        ph = m.contact.phone_number
    else:
        if validate_phone(m.text):
            ph = m.text
        else:
            await m.answer(text="Iltimos, to'g'ri formatda kiriting: ", reply_markup=reg_phone)


    if ph:
        await state.update_data(phone=ph)
        data = await state.get_data()

        user = {
            'name' : data.get('name'),
            'phone' : data.get('phone'),
            "username" : u_name,
            'chat_id' : m.chat.id,
            'is_admin' : False
        }

        users.append(user)
        add_user(users=users)

        await state.clear()
        await m.answer(text=end_reg, reply_markup=ReplyKeyboardRemove())

    with open('users.json', 'w') as f:
        json.dump(users, f, indent=4)


