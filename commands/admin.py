from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
from text_buttons import *

from .user import u_router, F
from database import if_admin, if_registered


@u_router.message(Command('admin'))
async def admin_panel(m:Message):
    if if_admin(m.from_user.id):
        await m.answer(text=admin_panel_text, reply_markup=admin_panel_kb)
    elif if_registered(m.from_user.id):
        await m.answer(text="Siz Admin emassiz!")
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)

@u_router.message(F.text == "📦 Tahrirlash")
async def admin_panel(m:Message):
    if if_admin(m.from_user.id):
        ph = FSInputFile("media/tahrirlash_photo.jpg")
        await m.answer_photo(photo=ph, caption=tahrirlash_text, reply_markup=tahrirlash_kb)
    elif if_registered(m.from_user.id):
        await m.answer(text="Siz Admin emassiz!")
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)




