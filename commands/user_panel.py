from .user import *
from aiogram.types import FSInputFile, CallbackQuery
from database import search_book, get_orders, del_book_order, get_order_quantity, upd_order_quantity, save_order_next
from states import Search

from database import get_checked_quantity, upd_checked_quantity, get_cheked_books, save_checked_order, save_checked_book, del_ch_books
from checkers import get_books_list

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
    books = get_books_list(s_data.get('s_by'), s_data.get('text'))
    await state.clear()


    if books:
        await m.answer(text=books[0], reply_markup=books[1])
    else:
        await m.answer(f"{m.text} nomli {s_data.get('s_by').capitalize()} mavjud emas")
    
@u_router.callback_query(F.data.startswith("cancel_books"))
async def back_search(c: CallbackQuery):
    if if_registered(c.from_user.id):
        await c.message.edit_reply_markup(reply_markup=None)
        await c.message.answer("🔎 Qidirish uchun mezonni tanlang: ", reply_markup=ReplyKeyboardRemove())

        await c.message.answer( text=izlash_text, reply_markup=izlash_inb)
    else:
        await c.message.answer("Ishlatishdan avval ro'yhatdan o'ting: ", reply_markup=reg_kb)



@u_router.callback_query(F.data.startswith("next"))
async def next_page_book(c: CallbackQuery):
    s_name = c.data.split("_")[1]
    text = c.data.split("_")[2]
    page = int(c.data.split("_")[-1])

    data = get_books_list(s_name, text, page=page)

    await c.message.edit_text(text=data[0])
    await c.message.edit_reply_markup(reply_markup=data[1])


@u_router.callback_query(F.data.startswith("back"))
async def back_page_book(c: CallbackQuery):
    s_name = c.data.split("_")[1]
    text = c.data.split("_")[2]
    page = int(c.data.split("_")[-1])

    data = get_books_list(s_name, text, page=page)

    await c.message.edit_text(text=data[0])
    await c.message.edit_reply_markup(reply_markup=data[1])


@u_router.callback_query(F.data.startswith("book_id"))
async def save_checked_book(c: CallbackQuery):
    book_id = c.data.split("_")[-1]
    user_id = c.from_user.id
    
    save_checked_book(book_id, user_id)
    await c.answer('Tanlandi!')


@u_router.callback_query(F.data.startswith("send_books"))
async def send_checked_books(c:CallbackQuery):
    data = get_cheked_books(c.from_user.id)
    if data:
        for i in data:
            if i[-2]:
                photo = FSInputFile(path=i[-2])
            else:
                photo = FSInputFile(path="media/img_not_found.jph")
            await c.message.answer_photo(photo=photo, caption=f"•Nomi: {i[1]}\n•Yozuvchi: {i[2]}\n•Janri: {i[3]}", reply_markup=add_sub_ch_books(i[0], i[-1]))
    else:
        await c.message.answer("Siz kitob tanlamadingiz!")

    del_ch_books(c.from_user.id)













@u_router.message(F.text  == "🛍 Savat")
async def panel_menu(m:Message):
    if if_registered(m.from_user.id):
        data = get_orders(m.from_user.id)
        if data:
            await m.answer("Sizning Savatingiz: ", reply_markup=izlash_start_kb)
            for i in data:
                if i[5]:
                    ph = FSInputFile(i[5])
                else:
                    ph = FSInputFile(path="media/img_not_found.jpg")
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

















