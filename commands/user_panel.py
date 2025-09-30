from .user import *
from aiogram.types import FSInputFile, CallbackQuery
from database import search_book, get_orders
from states import Search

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


@u_router.message(F.text  == "🔎 Izlash")
async def panel_menu(m:Message):
    if if_registered(m.from_user.id):
        await m.delete()
        await m.answer("🔎 Qidirish uchun mezonni tanlang: ", reply_markup=ReplyKeyboardRemove())

        await m.answer( text=izlash_text, reply_markup=izlash_inb)
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)


@u_router.callback_query(F.data.startswith('search'))
async def izlash_by(c:CallbackQuery, state:FSMContext):
    await state.set_state(Search.s_by)


    await c.message.edit_reply_markup(None)
    
    data = c.data.split('_')[-1]
    await state.update_data(s_by=data)
    
    if data == 'name':
        await c.message.answer("Sarlavha yoki undan parcha kiriitng: ")
    elif data == 'genre':
        await c.message.answer("Janr kiriitng: ")
    elif data == 'author':
        await c.message.answer("Muallif ismini kiriitng: ")
    elif data == 'back':
        ph = FSInputFile("media/user_menu_photo.jpg")
        await c.message.answer_photo(photo=ph, caption=user_menu_text, reply_markup=user_menu_kb)
    else:
        await c.message.answer("Noto'gri so'rov kiritildi.")

    await state.set_state(Search.text)

    

@u_router.message(Search.text)
async def izlash_c(m:Message,  state:FSMContext):
    await state.update_data(text=m.text)

    s_data = await state.get_data()
    books = search_book(s_data.get('s_by'), s_data.get('text'))
    await state.clear()

    if books:
        pass
    else:
        if s_data.get('s_by') == 'name':
            await m.answer(f"'{m.text}' nomli sarlavha topilmadi")
        elif s_data.get('s_by') == 'genre':
            await m.answer(f"'{m.text}' nomli janr topilmadi")
        elif s_data.get('s_by') == 'author':
            await m.answer(f"'{m.text}' nomli muallif topilmadi")

    
@u_router.message(F.text  == "🛍 Savat")
async def panel_menu(m:Message):
    if if_registered(m.from_user.id):
        await m.delete()
        data = get_orders(m.from_user.id)
        if data:
            await m.answer("Sizning Savatingiz: ", reply_markup=izlash_start_kb)
            for i in data:
                orders_inb = InlineKeyboardMarkup(inline_keyboard=[
                    [InlineKeyboardButton(text='➖', callback_data='order_sub'), InlineKeyboardButton(text=f"{i[6]}", callback_data="order_quantity"), InlineKeyboardButton(text="➕", callback_data="order_add")],
                    [InlineKeyboardButton(text="🗑 O‘chirish", callback_data='order_delete'), InlineKeyboardButton(text="✅ Saqlash", callback_data='order_save')]
                ])

                ph = FSInputFile(i[4])
                if i[2]:
                    janr = i[2]
                else: 
                    janr = "No'malum"

                if i[3]:
                    description = i[3]
                else:
                    description = "Mavjud emas"

                await m.answer_photo(photo=ph, caption=f"• Nomi: {i[0]} \n• Muallif: {i[1]} \n• Janri: {janr} \n• Narxi: {i[5]}", reply_markup=orders_inb)
        else:
            await m.answer("Sizning savatingiz bo'sh!", reply_markup=ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="⬅️ Ortga")]], resize_keyboard=True))
    
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)