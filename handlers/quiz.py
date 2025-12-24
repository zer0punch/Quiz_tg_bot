from aiogram import Router, types, F
from aiogram.filters.command import Command
from data.quiz_data import QUIZ_DATA
from database.async_db import get_state, set_state, reset_state, save_result, get_user_stats, get_top
from services.quiz_service import send_question

router = Router()

@router.message(F.text == "Начать игру")
@router.message(Command("quiz"))
async def cmd_quiz(message: types.Message):
    # Сообщаем о начале квиза
    await message.answer("Давайте начнем квиз!")

    # Сбрасывем состояния и запускаем квиз
    await reset_state(message.from_user.id)

    # Запрашиваем новый вопрос
    await send_question(message, message.from_user.id)

@router.callback_query(F.data.startswith("answer:"))
async def process_answer(callback: types.CallbackQuery):
    # Убираем кнопки у предыдущего сообщения
    await callback.bot.edit_message_reply_markup(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        reply_markup=None
    )

    # Получаем текущий выбранного ответа
    selected_index = int(callback.data.split(":")[1])

    # Получаем текущий индекс вопроса
    current_question_index, score = await get_state(callback.from_user.id)

    # Получаем данные вопроса
    current_question = QUIZ_DATA[current_question_index]
    correct_index = current_question['correct_option']    

    selected_text = current_question['options'][selected_index]
    correct_text = current_question['options'][correct_index]

    # Проверяем ответ пользователя
    if selected_index == correct_index:
        score += 1
        await callback.message.answer(
            f"👉 Ваш ответ: _{selected_text}_\n"
            f"✅ *Верно*",
            parse_mode="Markdown"
        )
    else:
        await callback.message.answer(
            f"❌ *Неправильно*\n\n"
            f"👉 Ваш ответ: _{selected_text}_\n"
            f"✅ Правильный ответ: *{correct_text}*",
            parse_mode="Markdown"
        )

    # Обновляем состояние
    current_question_index += 1
    await set_state(callback.from_user.id, current_question_index, score)

    # Проверяем, есть ли еще вопросы
    if current_question_index >= len(QUIZ_DATA):
        total = len(QUIZ_DATA)
        # Сохраняем результат
        await save_result(callback.from_user.id, last_score=score)
        
        await callback.message.answer(f"🏁 Квиз завершён!\nВаш результат: {score}/{total}")
        return
    
    # Следующий вопрос
    await send_question(callback.message, callback.from_user.id)