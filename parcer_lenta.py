import requests
import lxml
from bs4 import BeautifulSoup
import time
import hashlib
import sqlite3

def get_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def job():
    new = get_latest_new()
    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()

    try:
        cursor.execute('''INSERT INTO news (title, url, hash) VALUES (?, ?, ?)''',
                       (new[0], new[1], new[2]))
        conn.commit()
        print(f'Успешно добавлена новость: {new[0]}')
    except sqlite3.IntegrityError:
        print(f'Такая новость уже существует: {new[0]}')
    conn.close()

def get_latest_new():
    url = 'https://lenta.ru/'

    req = requests.get(url)
    src = req.text
    soup = BeautifulSoup(src, 'lxml')
    tn = soup.find("div", class_="topnews__column").find("a", class_='card-mini _topnews')
    top_new_url = url[:-1] + tn.get('href')
    top_new_text = tn.find("h3").text
    top_new_hash = get_hash(top_new_text)
    return top_new_text, top_new_url, top_new_hash

