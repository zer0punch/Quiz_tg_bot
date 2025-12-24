from aiogram import Bot, Dispatcher
from handlers.start import router as start_router
from handlers.quiz import router as quiz_router
from handlers.stats import router as stats_router

def build_bot():
    API_TOKEN = "8294125561:AAEQCR7SG7nyX-4t_h6V-D_rA2I-dRyLrns"

    # Создаем объект бота
    bot = Bot(token=API_TOKEN)

    # Создаем диспетчер
    dp = Dispatcher()

    # Регистрируем хэндлеры
    dp.include_router(start_router)
    dp.include_router(quiz_router)
    dp.include_router(stats_router)

    return bot, dp
