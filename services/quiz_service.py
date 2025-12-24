from aiogram import types
from data.quiz_data import QUIZ_DATA
from database.async_db import get_state
from keyboards.inline import generate_options_keyboard

async def send_question(message: types.Message, user_id: int):
    # Получаем текущий индекс вопроса из базы
    current_question_index, _score = await get_state(user_id)
    # Защита на случай, если индекс вышел за диапазон
    if current_question_index >= len(QUIZ_DATA):
        await message.answer("Вопросы закончились. Нажмите /quiz чтобы начать заново.")
        return
    # Получаем варианты ответов
    options = QUIZ_DATA[current_question_index]['options']
    # Генерируем кнопки с вариантами ответов
    keyboard = generate_options_keyboard(options)
    # Отправляем вопрос пользователю
    await message.answer(
        QUIZ_DATA[current_question_index]['question'],
        reply_markup=keyboard
    )