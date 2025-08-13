import requests
import lxml
from bs4 import BeautifulSoup
import time
import hashlib
import sqlite3
from db_init import add_new_to_db

def get_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def get_latest_new():
    url = 'https://lenta.ru/'

    req = requests.get(url)
    src = req.text
    soup = BeautifulSoup(src, 'lxml')
    tn = soup.find("div", class_="topnews__column").find("a", class_='card-mini _topnews')
    top_new_url = url[:-1] + tn.get('href')
    top_new_text = tn.find("h3").text
    top_new_hash = get_hash(top_new_text)
    
    # Проверяем, есть ли уже такая новость в базе
    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM news WHERE hash = ?", (top_new_hash,))
    count = cursor.fetchone()[0]
    conn.close()
    
    # Добавляем только если новости еще нет
    if count == 0:
        add_new_to_db(top_new_text, top_new_url, top_new_hash)
        return top_new_text, top_new_url, top_new_hash
    else:
        return None  # Новость уже есть в базе

