from .connect import get_connect


def query_sql(sql):
    with get_connect() as db:
        with db.cursor() as dbc:
            dbc.execute(sql)

        

        
