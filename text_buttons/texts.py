start = """ 
📚 Assalomu alaykum va xush kelibsiz!
Siz hozir onlayn kitob do‘konimizga tashrif buyurdingiz.

Bu yerda siz:
✨ Eng yangi va mashhur kitoblarni topasiz
✨ Turli janrlarda adabiyotlarni kashf qilasiz
✨ Qulay narxlar va tezkor xizmatdan bahramand bo‘lasiz

🔍 Istalgan kitobni osongina qidiring va tanlang — bilimga yo‘lingiz shu yerdan boshlanadi!

Botdan to'liq foydalanishni hohlasangiz oldin ro'yhatdan o'ting
"""

start_wreg = """ 
📚 Assalomu alaykum va xush kelibsiz!
Siz hozir onlayn kitob do‘konimizga tashrif buyurdingiz.

Bu yerda siz:
✨ Eng yangi va mashhur kitoblarni topasiz
✨ Turli janrlarda adabiyotlarni kashf qilasiz
✨ Qulay narxlar va tezkor xizmatdan bahramand bo‘lasiz

🔍 Istalgan kitobni osongina qidiring va tanlang — bilimga yo‘lingiz shu yerdan boshlanadi! 

Foydalanishdan boshlash uchun /panel yuboring.
"""


reg_name = """
📚 Ro‘yxatdan o‘tishni boshlaymiz!  

Iltimos, to'liq ismingizni kiriting ✍️  
Masalan: Azizov Aziz
"""

reg_phone = """
Rahmat! 🙌  

Endi telefon raqamingizni yozib qoldiring yoki tugmani bosib ulashing:
"""

end_reg = """
👏 Ro‘yxatdan o‘tish yakunlandi!  

📖 Kitoblar sizni kutmoqda...  
Klassika, zamonaviy adabiyot va bestsellerlar barchasi bir joyda.  
Boshlash uchun menyudan kerakli bo‘limni tanlang. 🌟

Foydalanishni boshlash uchun /panel yuboring

"""



panel_t = """Bu — sizning qulay boshqaruv panelingiz. Quyida kerakli bo‘limni tanlang:

📚 Menu
➡️ Turli janrdagi kitoblarni ko‘rib chiqing: klassika, zamonaviy, detektiv va yana ko‘plab to‘plamlar sizni kutmoqda.

🛍 Savat
➡️ Yoqtirgan kitoblaringizni saqlang va buyurtma berishdan oldin ularni ko‘rib chiqing. Xarid qilish — endi yanada oson!

📞 Bog‘lanish
➡️ Savollaringiz bormi? Biz bilan tezkor aloqa o‘rnatib, yordam olishingiz mumkin."""


user_menu_text = """📚 Yordamchi Menu 

Bu yerda siz uchun eng yaxshi adabiyotlar jamlangan: 

🔎 Qidirish – kerakli kitobni topish uchun  
🆕 Yangi – eng so‘nggi qo‘shimchalar  
📚 Barchasi – to‘liq kutubxonamiz  
💸 Chegirmalar – arzon narxlardagi kitoblar  

O‘zingizga kerakli bo‘limni tanlang va kitoblar olamiga sho‘ng‘ing ✨"""

admin_panel_text = """👋 Salom, Admin!

Boshqaruv paneliga xush kelibsiz! 🚀
Bu yerda siz qilishingiz mumkin bo‘lgan ishlar:

📦 Tahrirlash:
🛍 Mahsulotlarni qo‘shish yoki o‘chirish
✏️ Mahsulotlarni tahrirlash

🛒 Buyurtmalar:
🧾 Buyurtmalarni ko‘rish va boshqarish

⚙️ Boshqaruv paneli:
👥 Foydalanuvchilarni kuzatish va boshqarish
🛠️ Boshqa sozlamalar"""

tahrirlash_text = """✏️ Tahrirlash Paneli ✏️

Bu yerda siz mahsulotlaringizni boshqarishingiz mumkin:

➕ Qo‘shish — yangi mahsulot qo‘shing.
🖊 Tahrirlash — mavjud mahsulotlarni o‘zgartiring.
⬅️ Orqaga — oldingi menyuga qayting.

📌 Qulay va tezkor boshqaruv uchun tugmalardan foydalaning! 🚀"""

izlash_text = """
• Sarlavha — to‘liq yoki qisman nom bo‘yicha.

• Janr — adabiy janr yoki mavzu.

• Yozuvchi — muallif to‘liq yoki qisman ismi.

Misol so‘rovlar:
- Sarlavha: Anna Karenina
- Janr: Detektiv
- Yozuvchi: Dostoevskiy"""

NUM_PEG = 10 

def numeration_text(data, page: int, total_page: int) -> str:
    st = (page - 1) * NUM_PEG
    end = st + NUM_PEG
    books_page = data[st:end]

    if not books_page:
        return "📚 Hech qanday natija topilmadi."

    text = f"📖 Natijalar — {page}/{total_page}\n\n"
    for idx, book in enumerate(books_page, start==st + 1):
        text += f"{idx+1}. {book[1]}\n"
    return text



