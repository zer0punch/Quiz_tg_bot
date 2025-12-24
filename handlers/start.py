from aiogram import Router, types
from aiogram.filters.command import Command
from keyboards.reply import start_keyboard

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    # Отправляем приветственное сообщение с кнопкой начала игры
    await message.answer(
        "Добро пожаловать в квиз!",
        reply_markup=start_keyboard()
    )