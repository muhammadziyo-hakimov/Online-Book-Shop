from .connect import get_connect

def query_sql(sql, params=None):
    with get_connect() as db:
        cur = db.cursor()
        cur.execute(sql, params or ())
        db.commit()


def create_table():
    with get_connect() as db:
        cur = db.cursor()
        cur.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL UNIQUE,
                username TEXT,
                chat_id INTEGER NOT NULL UNIQUE,
                is_admin BOOLEAN DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                author TEXT NOT NULL,
                description TEXT NOT NULL,
                price INTEGER NOT NULL,
                genre TEXT NOT NULL,
                quantity INTEGER DEFAULT 1,
                image TEXT
            );

            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                price INTEGER NOT NULL,
                quantity INTEGER DEFAULT 1,
                created_at TEXT DEFAULT (datetime('now')),
                status TEXT DEFAULT 'new',
                FOREIGN KEY (book_id) REFERENCES books(id),
                FOREIGN KEY (user_id) REFERENCES users(id)
            );
            """
        )
        db.commit()

create_table()





def add_user_db(name, phone, chat_id, username=None):
    with get_connect() as db:
        cur = db.cursor()
        cur.execute(
            "INSERT INTO users(name, phone, chat_id, username) VALUES(?, ?, ?, ?)",
            (name, phone, chat_id, username)
        )
        db.commit()


def if_registered(chat_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("SELECT * FROM users WHERE chat_id = ?", (chat_id,))
            return cur.fetchone()
    except Exception as e:
        print("if_registered error:", e)
        return None


def if_admin(chat_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("SELECT * FROM users WHERE chat_id = ?", (chat_id,))
            data = cur.fetchone()
            if data:
                ad = data[5]  
                return ad
            return None
    except Exception as e:
        print("if_admin error:", e)
        return None


def search_book(column, find):
    try:
        with get_connect() as db:
            cur = db.cursor()
            sql = f"SELECT * FROM books WHERE LOWER({column}) LIKE LOWER(?)"
            cur.execute(sql, (f"%{find}%",))
            return cur.fetchall()
        
    except Exception as e:
        print("search_book error:", e)
        return None


def get_orders(chat_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("""
                SELECT b.id, b.name, b.author, b.genre, b.description, b.image,
                       o.price, o.quantity
                FROM orders o
                JOIN books b ON o.book_id = b.id
                JOIN users u ON o.user_id = u.id
                WHERE u.chat_id = ?
            """, (chat_id,))
            return cur.fetchall()
    except Exception as e:
        print("get_orders error:", e)
        return None


def del_book_order(book_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("DELETE FROM orders WHERE book_id = ?", (book_id,))
            db.commit()
    except Exception as e:
        print("del_book_order error:", e)


def upd_order_quantity(count, book_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("UPDATE orders SET quantity = ? WHERE book_id = ?", (count, book_id))
            db.commit()
    except Exception as e:
        print("upd_order_quantity error:", e)


def get_order_quantity(book_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("SELECT quantity FROM orders WHERE book_id = ?", (book_id,))
            return cur.fetchone()
    except Exception as e:
        print("get_order_quantity error:", e)


def save_order_next(book_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("UPDATE orders SET status = 'Saved' WHERE book_id = ?", (book_id,))
            db.commit()
    except Exception as e:
        print("save_order_next error:", e)



def get_checked_quantity(book_id, user_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("SELECT quantity FROM checked_books WHERE book_id = ? and user_id = ?", (book_id, user_id))
            return cur.fetchone()
    except Exception as e:
        print("get_order_quantity error:", e)


def get_cheked_books(chat_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("""
                SELECT b.id, b.name, b.author, b.genre, b.description, b.image, c.quantity
                FROM checked_books c
                JOIN books b ON o.book_id = b.id
                JOIN users u ON o.user_id = u.id
                WHERE u.chat_id = ?
            """, (chat_id,))
            return cur.fetchall()
    except Exception as e:
        print("get_checked_books error:", e)
        return None


def upd_checked_quantity(count, book_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("UPDATE checked_books SET quantity = ? WHERE book_id = ?", (count, book_id))
            db.commit()
    except Exception as e:
        print("upd_checked_quantity error:", e)


def save_checked_order(book_id, user_id, price):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("""
                INSERT INTO orders(book_id, user_id, price) VAUES(?, ?, ?)
            """, (book_id, user_id, price, book_id, user_id))
            db.commit()
    except Exception as e:
        print("save_checked_order error:", e)

def del_ch_books(user_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("""
                Delete from checked_books where user_id = ?
            """, (user_id, ))
            db.commit()
    except Exception as e:
        print("del_ch_books error:", e)


def save_checked_book(book_id, user_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.executescript("""
                INSERT INTO checked_books(book_id, user_id) VAUES(?, ?)
            """, (book_id, user_id))
            db.commit()
    except Exception as e:
        print("save_checked_order error:", e)