from .user import *
from aiogram.types import FSInputFile, CallbackQuery
from database import search_book, get_orders, del_book_order, get_order_quantity, upd_order_quantity, save_order_next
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
        await m.answer_photo(photo=ph, caption=user_menu_text, reply_markup=user_menu_kb)
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)


@u_router.message(F.text  == "🔎 Izlash")
async def search_menu(m:Message):
    if if_registered(m.from_user.id):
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
        data = get_orders(m.from_user.id)
        if data:
            await m.answer("Sizning Savatingiz: ", reply_markup=izlash_start_kb)
            for i in data:
                ph = FSInputFile(i[5])
                if i[3]:
                    janr = i[3]
                else: 
                    janr = "No'malum"

                if i[4]:
                    description = i[4]
                else:
                    description = "Mavjud emas"

                await m.answer_photo(photo=ph, caption=f"• Nomi: {i[1]} \n• Muallif: {i[2]} \n• Janri: {janr} \n• Narxi: {i[6]}", reply_markup=orders_inb(i[0], get_order_quantity(i[0])[0]))
        else:
            await m.answer("Sizning savatingiz bo'sh!", reply_markup=ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="⬅️ Ortga")]], resize_keyboard=True))
    
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)


@u_router.message(F.text == "⬅️ Ortga")
async def back_to_panel(m:Message):
    if if_registered(m.from_user.id):
        ph = FSInputFile("media/panel_photo.jpg")
        await m.delete()
        await m.answer_photo(photo=ph, caption=panel_t, reply_markup=panel_kb)
    else:
        await m.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)


@u_router.callback_query(F.data.startswith("order_sub"))
async def subtract_order_count(c:CallbackQuery):
    data = get_orders(c.from_user.id)
    for i in data:
        b_id = int(c.data.split("_")[-1])
        if i[0] == b_id:
            print(b_id, i[0])
            cnt = int(c.data.split("_")[-2])
            if cnt < 1:
                c.answer("Boshqa ayrib bo'lmaydi!")
            else: 
                cnt -= 1
            upd_order_quantity(cnt, b_id)
            await c.message.edit_reply_markup(reply_markup=orders_inb(b_id, get_order_quantity(b_id)[0]))
            


@u_router.callback_query(F.data.startswith("order_add"))
async def add_order_count(c:CallbackQuery):
    data = get_orders(c.from_user.id)
    for i in data:
        b_id = int(c.data.split("_")[-1])
        if i[0] == b_id:
            print(b_id, i[0])
            cnt = int(c.data.split("_")[-2])
            if cnt > 9:
                c.answer("Boshqa qo'shib bo'lmaydi!")
            else: 
                cnt += 1
            upd_order_quantity(cnt, b_id)
            await c.message.edit_reply_markup(reply_markup=orders_inb(b_id, get_order_quantity(b_id)[0]))
            


@u_router.callback_query(F.data.startswith("order_delete"))
async def delete_order_book(c:CallbackQuery):
    b_id = c.data.split("_")[-1]
    del_book_order(b_id)

    await c.message.edit_reply_markup(reply_markup=None)
    await c.answer("Savatdan o'chirildi!")

@u_router.callback_query(F.data.startswith("order_save"))
async def save_order_status(c:CallbackQuery):
    b_id = int(c.data.split("_")[-1])
    save_order_next(b_id)
    await c.message.edit_reply_markup(reply_markup=None)
    await c.answer("Saqlandi!")











