from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
import asyncio
import sqlite3
from keyboards import reg_keyboard
from db_init import add_user



router = Router()



@router.message(CommandStart())
async def get_started(message: Message):
    await message.answer(f"Привет! Для того, чтобы продолжить, необходимо зарегистрироваться (Достаточно нажать на кнопку).", reply_markup=reg_keyboard.as_markup())

@router.callback_query(F.data == 'register')
async def registration(callback: CallbackQuery):
    await callback.answer()
    try:
        chat_id = callback.message.chat.id
        user_id = callback.from_user.id
        username = callback.from_user.username or f"user_{user_id}"  
        
        if add_user(user_id, username, chat_id):
            await callback.message.answer('✅ Вы успешно зарегистрированы! Ожидайте прихода новостей сюда, в наш с Вами чат!')
        else:
            await callback.message.answer('❌ Произошла ошибка при регистрации. Попробуйте еще раз.')
    except Exception as e:
        print(f"Ошибка при регистрации пользователя: {e}")
        await callback.message.answer('❌ Произошла ошибка при регистрации. Попробуйте еще раз.')


@router.message(Command('anek'))
async def anekdot(message: Message):
    await message.answer('соси это скрытая функция, ты как о ней узнал ?')

@router.message(Command('status'))
async def status(message: Message):
    # Проверяем количество пользователей
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    users_count = cursor.fetchone()[0]
    conn.close()
    
    # Проверяем количество новостей
    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM news")
    news_count = cursor.fetchone()[0]
    conn.close()
    
    await message.answer(f"📊 Статус бота:\n\n👥 Зарегистрированных пользователей: {users_count}\n📰 Новостей в базе: {news_count}\n\nБот работает и отслеживает новости с Lenta.ru каждые 2 минуты!")