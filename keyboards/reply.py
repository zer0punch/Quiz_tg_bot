from aiogram import types
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def start_keyboard():
    # Создаем сборщик клавиатур типа Reply
    builder = ReplyKeyboardBuilder()
    # Добавляем кнопки
    builder.add(types.KeyboardButton(text="Начать игру"))
    builder.add(types.KeyboardButton(text="Моя статистика"))
    builder.add(types.KeyboardButton(text="Топ игроков"))
    # Расставляем по 1 кнопке в строке
    builder.adjust(1)
    # Возвращаем клавиатуру
    return builder.as_markup(resize_keyboard=True)