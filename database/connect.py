import sqlite3

def get_connect():
    return sqlite3.connect("database.db")


