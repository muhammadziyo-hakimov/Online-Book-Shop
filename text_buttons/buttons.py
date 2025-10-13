from aiogram.types import ReplyKeyboardMarkup, ReplyKeyboardRemove, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


reg_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Ro'yhatdan o'tish")]
], resize_keyboard=True)

phone_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="📞Telefon raqami ulashish", request_contact=True)]
], resize_keyboard=True)


panel_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="📚 Menu")],
    [KeyboardButton(text="🛍 Savat")],
    [KeyboardButton(text="📞 Bog‘lanish")]
], resize_keyboard=True)

user_menu_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🔎 Izlash"), KeyboardButton(text="🌐 Barchasi")],
    [KeyboardButton(text="🏷️ Chegirmalar"), KeyboardButton(text="✨ Yangiliklar")],
    [KeyboardButton(text="⬅️ Ortga")]
], resize_keyboard=True, one_time_keyboard=True)

admin_panel_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="📦 Tahrirlash")],
    [KeyboardButton(text="🛒 Buyurtmalar")],
    [KeyboardButton(text="⚙️ Boshqaruv paneli")]
], resize_keyboard=True)

tahrirlash_kb =  ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='➕ Qo‘shish')],
    [KeyboardButton(text='🖊 Tahrirlash')],
    [KeyboardButton(text='🔙 Ortga')]
], resize_keyboard=True)


izlash_inb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Sarlavha", callback_data='search_name'), InlineKeyboardButton(text="Janr", callback_data="search_genre")],
    [InlineKeyboardButton(text="Yozuvchi", callback_data="search_author")],
    [InlineKeyboardButton(text="⬅️ Ortga", callback_data="search_back")]
])

izlash_start_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="⬅️ Ortga"), KeyboardButton(text="Keyingisi ➡️")]
], resize_keyboard=True)


def orders_inb(book_id, count): 
        
    return InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='➖', callback_data=f'order_sub_{count}_{book_id}'), InlineKeyboardButton(text=f"{count}", callback_data="none"), InlineKeyboardButton(text="➕", callback_data=f"order_add_{count}_{book_id}")],
    [InlineKeyboardButton(text="🗑 O‘chirish", callback_data=f'order_delete_{book_id}'), InlineKeyboardButton(text="✅ Saqlash", callback_data=f'order_save_{count}_{book_id}')]
    ])
    




PEG_NEXT = 10


def book_list_numeration(data, page: int, total_page: int,search_name,text):
    
    start = (page - 1) * PEG_NEXT
    end = start + PEG_NEXT
    books_page = data[start:end]

    inline_b = []

    top_in = []
    low_in = []
    for idx, book in enumerate(books_page, start=start + 1):
        if idx <= (page - 1) * PEG_NEXT+5:
            top_in.append(
            InlineKeyboardButton(
                text=f"{idx}",
                callback_data=f"book_id_{book[0]}"
            )
        )
        else:
            low_in.append(
                InlineKeyboardButton(
                    text=f"{idx}",
                    callback_data=f"book_id_{book[0]}"
                )
            

            )

    inline_b.append(top_in)

    if low_in:
        inline_b.append(low_in)


    nav_buttons = []

    if page > 1:
        nav_buttons.append(
            InlineKeyboardButton(text =f"⏪ Oldingi", callback_data=f"back_{search_name}_{text}_{page-1}")
        )

    nav_buttons.append(
        InlineKeyboardButton(text =f"{page}/{total_page}", callback_data="page_info")
    )

    if page < total_page:
        nav_buttons.append(
            InlineKeyboardButton(text =f"Keyingi ⏭️", callback_data=f"next_{search_name}_{text}_{page+1}")
        )

    inline_b.append(nav_buttons)
    inline_b.append([
        InlineKeyboardButton(text="↩️ Ortga",callback_data="cancel_books"),
        InlineKeyboardButton(text="📤 Yuborish",callback_data="send_books")])

    return InlineKeyboardMarkup(inline_keyboard=inline_b)





def add_sub_ch_books(book_id,count):

    buttons = InlineKeyboardMarkup(
        inline_keyboard=[
           [
                InlineKeyboardButton(text="➖",callback_data=f"minus_{count}_{book_id}"),
                InlineKeyboardButton(text = f"{count}",callback_data="values"),
                InlineKeyboardButton(text="➕",callback_data=f"plus_{count}_{book_id}")
                ],
            [
                InlineKeyboardButton(text="🗑️ Cancel", callback_data=f"delete_{book_id}"),
                InlineKeyboardButton(text="🛒 Saqlash",callback_data=f"save_{count}_{book_id}")

            ]
        ]
    )

    return buttons