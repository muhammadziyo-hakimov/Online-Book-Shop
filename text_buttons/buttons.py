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
    [KeyboardButton(text='⬅️ Ortga')]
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
    