from aiogram import Router, types, F
from aiogram.filters.command import Command
from database.async_db import get_user_stats, get_top

router = Router()

@router.message(F.text == "Моя статистика")
@router.message(Command("stats"))
async def cmd_stats(message: types.Message):
    # Вывод статистики пользователя
    row = await get_user_stats(message.from_user.id)

    if row is None:
        await message.answer("Пока нет статистики. Ты можешь сыграть в квиз через команду /quiz")
        return

    last_score, best_score, attempts, last_finished_at = row
    
    await message.answer(
        "📊 Ваша статистика:\n"
        f"Последний результат: {last_score}\n"
        f"Лучший результат: {best_score}\n"
        f"Попыток: {attempts}\n"
        f"Последнее прохождение: {last_finished_at}"
    )

@router.message(F.text == "Топ игроков")
@router.message(Command("top"))
async def cmd_top(message: types.Message):
    rows = await get_top(10)

    if not rows:
        await message.answer("Пока нет результатов в таблице лидеров.")
        return

    lines = ["🏆 Топ игроков (по лучшему результату):"]
    for i, (user_id, best, last, attempts, _finished_at) in enumerate(rows, start=1):
        lines.append(f"{i}. {user_id}: best={best}, last={last}, attempts={attempts}")
  
    await message.answer("\n".join(lines))