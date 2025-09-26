from .user import *
from aiogram.types import FSInputFile

@u_router.message(Command('panel'))
async def panel_c(m:Message):
    if if_registered(m.from_user.id):
        ph = FSInputFile("media/panel_photo.jpg")
        await m.delete()
        await m.answer_photo(photo=ph, caption=panel_t, reply_markup=panel_kb)
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)


@u_router.message(F.text  == "📚 Menu")
async def panel_menu(m:Message):
    if if_registered(m.from_user.id):
        ph = FSInputFile("media/user_menu_photo.jpg")
        await m.delete()
        await m.answer_photo(photo=ph, caption=user_menu_text, reply_markup=user_menu_kb)
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)

    
