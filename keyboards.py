from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup ,InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

#Клавиатура для регистрации
reg_keyboard = InlineKeyboardBuilder()
reg_keyboard.button(text='Зарегистрироваться', callback_data='register')