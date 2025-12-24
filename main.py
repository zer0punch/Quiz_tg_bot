import asyncio
import logging
from bot import build_bot
from database.async_db import create_tables

# Включаем логирование, чтобы не пропустить важные сообщения
logging.basicConfig(level=logging.INFO)

async def main():
    # Создаем таблицу базы данных
    await create_tables()

    # Создаем бота и диспетчер
    bot, dp = build_bot()

    # Запускаем процесс поллинга новых апдейтов
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
