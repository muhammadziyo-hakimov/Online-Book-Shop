from aiogram.types import ReplyKeyboardMarkup, ReplyKeyboardRemove, KeyboardButton

reg_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Ro'yhatdan o'tish")]
], resize_keyboard=True)

phone_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="📞Telefon raqami ulashish", request_contact=True)]
], resize_keyboard=True)