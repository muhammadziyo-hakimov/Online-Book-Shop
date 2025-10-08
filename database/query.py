from .connect import get_connect


def query_sql(sql, params=None):
    with get_connect() as db:
        db.autocommit=True
        with db.cursor() as dbc:
            dbc.execute(sql, params)


def add_user_db(name, phone, chat_id, username=None):
    with get_connect() as db:
        db.autocommit=True
        with db.cursor() as dbc:
            dbc.execute("Insert into users(name, phone, chat_id,  username) values(%s, %s, %s, %s)", (name, phone,  chat_id, username))

def if_registered(chat_id):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
                dbc.execute("select * from users where chat_id=%s", (chat_id, ))

                return dbc.fetchone()
    except:
        return None       

    
def if_admin(chat_id):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
                dbc.execute("select * from users where chat_id=%s", (chat_id, ))

                data = dbc.fetchone()

                ad = data[5]

                return ad
    except:
        return None   
    
def search_book(data, find):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
            
                dbc.execute("select * from books where %s ilike %s", (data, f"'%{find}%'"))

                return dbc.fetchall()
    except:
        return None  

def get_orders(chat_id):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
            
                dbc.execute("""select b.id, b.name, b.author, b.genre, b.description, b.image, o.price, 
                            o.quantity from orders o 
                            join books b on o.book_id = b.id 
                            join users u on o.user_id = u.id where u.chat_id = %s""", (chat_id, ))

                return dbc.fetchall()
    except:
        return None  
    



def del_book_order(book_id):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
                dbc.execute("delete from orders where book_id = %s", (book_id, ))
    except Exception as err:
        print(err)

    
def upd_order_quantity(count, book_id):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
                dbc.execute("update orders set quantity = %s where book_id = %s", (count, book_id))
    except Exception as err:
        print(err)

def get_order_quantity(book_id):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
                dbc.execute("select quantity from orders where book_id = %s", (book_id, ))

                return dbc.fetchone()
            
    except Exception as err:
        print(err)


def save_order_next(book_id):
    try:
        with get_connect() as db:
            db.autocommit=True
            with db.cursor() as dbc:
                dbc.execute("update orders set status = 'Saved' where book_id = %s", (book_id, ))
    except Exception as err:
        print(err)

