from .connect import get_connect


def query_sql(sql, params=None):
    with get_connect() as db:
        db.autocommit=True
        with db.cursor() as dbc:
            dbc.execute(sql, params)



        

        
