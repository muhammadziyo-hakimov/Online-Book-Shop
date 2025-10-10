from database import search_book

from text_buttons import book_list_numeration, numeration_text


PEG_NEXT = 10


def get_books_list(typ: str, text: str, page: int = 1):
   
    data = search_book(typ, text) 

    total_page = (len(data) - 1) // PEG_NEXT + 1 if data else 1

    text_message = numeration_text(data, page, total_page)
    keyboard = book_list_numeration(data, page, total_page, typ, text)

    return text_message, keyboard