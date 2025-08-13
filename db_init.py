import sqlite3

def create_news_db():
    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            hash TEXT UNIQUE NOT NULL)''')

    conn.commit()
    conn.close()


def create_users_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   user_id INTEGER NOT NULL UNIQUE,
                   nickname TEXT NOT NULL,
                   chat_id INTEGER NOT NULL)''')
    conn.commit()
    conn.close()
    
def add_user(user_id, nickname, chat_id):
    try:
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        # Проверяем, есть ли уже такой пользователь
        cursor.execute("SELECT COUNT(*) FROM users WHERE user_id = ?", (user_id,))
        count = cursor.fetchone()[0]
        
        if count == 0:
            # Добавляем нового пользователя
            cursor.execute('''
                INSERT INTO users (user_id, nickname, chat_id) VALUES (?, ?, ?)''',
                (user_id, nickname, chat_id))
            conn.commit()
            print(f"Пользователь {nickname} (ID: {user_id}) добавлен в базу")
        else:
            # Обновляем данные существующего пользователя
            cursor.execute('''
                UPDATE users SET nickname = ?, chat_id = ? WHERE user_id = ?''',
                (nickname, chat_id, user_id))
            conn.commit()
            print(f"Данные пользователя {nickname} (ID: {user_id}) обновлены")
        
        conn.close()
        return True
    except Exception as e:
        print(f"Ошибка добавления пользователя в БД: {e}")
        conn.close()
        return False

def add_new_to_db(title, url, hash):
    try:
        conn = sqlite3.connect("news.db")
        cursor = conn.cursor()

        cursor.execute('''
                INSERT INTO news (title, url, hash) VALUES (?, ?, ?)''', (title, url, hash))
        
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        # Новость уже существует
        conn.close()
        return False
    except Exception as e:
        print(f"Ошибка добавления новости в БД: {e}")
        conn.close()
        return False