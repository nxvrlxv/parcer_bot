from db_init import create_news_db, create_users_db
import parcer_lenta as pl
import time
import sqlite3
from config import token
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from handlers import router
import logging
import asyncio

bot = Bot(token=token)
dp = Dispatcher()

async def set_bot_commands():
    bot_commands = [
        BotCommand(command='/start', description='Начало работы'),
        BotCommand(command='/status', description='Статус бота'),
        BotCommand(command='/anek', description='анекдот')
    ]
    await bot.set_my_commands(bot_commands)

async def news_parcer():
    while True:
        try:
            new = pl.get_latest_new()
            
            # Если новость уже есть в базе, пропускаем
            if new is None:
                print("Новая новость не найдена, пропускаем...")
                await asyncio.sleep(120)
                continue
                
            # Получаем всех зарегистрированных пользователей
            conn = sqlite3.connect("users.db")
            cursor = conn.cursor()
            cursor.execute("SELECT chat_id FROM users")
            users = cursor.fetchall()
            conn.close()
            
            # Отправляем новость всем пользователям
            for user in users:
                try:
                    await bot.send_message(chat_id=user[0], text=f"📰 Последняя новость: \n\n{new[0]}\n\n🔗 {new[1]}")
                except Exception as e:
                    print(f"Ошибка отправки пользователю {user[0]}: {e}")
            
            print(f'Новость отправлена {len(users)} пользователям: {new[0]}')
            await asyncio.sleep(120)  # Используем asyncio.sleep вместо time.sleep
        except Exception as e:
            print(f"Ошибка в парсере новостей: {e}")
            await asyncio.sleep(120)

async def main():
    # Создаем базы данных если их нет
    create_users_db()
    create_news_db()
    
    dp.include_router(router)
    await set_bot_commands()
    
    # Запускаем парсер новостей как отдельную задачу
    asyncio.create_task(news_parcer())
    
    await dp.start_polling(bot)
    

if __name__ == '__main__':
    #create_db()
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Процесс завершен')
