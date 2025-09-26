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
    






        

        
