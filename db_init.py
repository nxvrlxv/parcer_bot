import sqlite3

def create_db():
    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()


    cursor.execute('''
    CREATE TABLE news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            hash TEXT UNIQUE NOT NULL)''')

    conn.commit()
    conn.close()