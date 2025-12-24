import aiosqlite
from datetime import datetime, timezone

DB_PATH = "quiz_bot.db"

async def create_tables():
    # Создаем соединение с базой данных (если она не существует, то она будет создана)
    async with aiosqlite.connect(DB_PATH) as db:
        # Таблица состояния прохождения
        await db.execute('''
            CREATE TABLE IF NOT EXISTS quiz_state (
                user_id INTEGER PRIMARY KEY,
                question_index INTEGER NOT NULL DEFAULT 0,
                score INTEGER NOT NULL DEFAULT 0
            )
        ''')
        # Таблица результатов
        await db.execute('''
            CREATE TABLE IF NOT EXISTS quiz_results (
                user_id INTEGER PRIMARY KEY,
                last_score INTEGER NOT NULL DEFAULT 0,
                best_score INTEGER NOT NULL DEFAULT 0,
                attempts INTEGER NOT NULL DEFAULT 0,
                last_finished_at TEXT
            )
        ''')
        # Сохраняем изменения
        await db.commit()

async def reset_state(user_id: int):
    # Создаем соединение с базой данных (если она не существует, она будет создана)
    async with aiosqlite.connect(DB_PATH) as db:
        # Вставляем новую запись или заменяем ее, если с данным user_id уже существует
        await db.execute('INSERT OR REPLACE INTO quiz_state (user_id, question_index, score) VALUES (?, ?, ?)', (user_id, 0, 0))
        # Сохраняем изменения
        await db.commit()

async def get_state(user_id: int) -> tuple[int, int]:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute('SELECT question_index, score FROM quiz_state WHERE user_id = ?', (user_id,)) as cursor:
            row = await cursor.fetchone()
            if row is not None:
                return (row[0], row[1]) 
            else:
                return (0, 0)

async def set_state(user_id: int, question_index: int, score: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('INSERT OR REPLACE INTO quiz_state (user_id, question_index, score) VALUES (?, ?, ?)', (user_id, question_index, score))
        await db.commit()

async def save_result(user_id: int, last_score: int):
    finished_at = datetime.now(timezone.utc).isoformat()

    async with aiosqlite.connect(DB_PATH) as db:
        # Достаем текущие значения (если есть)
        async with db.execute('SELECT best_score, attempts FROM quiz_results WHERE user_id = ?', (user_id,)) as cursor:
            row = await cursor.fetchone()
        if row is None:
            best_score = last_score
            attempts = 1
            await db.execute('''INSERT INTO quiz_results (user_id, last_score, best_score, attempts, last_finished_at) VALUES (?, ?, ?, ?, ?)''', (user_id, last_score, best_score, attempts, finished_at))
        else:
            old_best, old_attempts = row
            best_score = max(old_best, last_score)
            attempts = old_attempts + 1
            await db.execute('''
                UPDATE quiz_results
                SET last_score = ?, best_score = ?, attempts = ?, last_finished_at = ?
                WHERE user_id = ?
            ''', (last_score, best_score, attempts, finished_at, user_id))
        
        await db.commit()

async def get_user_stats(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute('''
            SELECT last_score, best_score, attempts, last_finished_at
            FROM quiz_results
            WHERE user_id = ?
        ''', (user_id,)) as cursor:
            return await cursor.fetchone()
        
async def get_top(limit: int = 10):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute('''
            SELECT user_id, best_score, last_score, attempts, last_finished_at
            FROM quiz_results
            ORDER BY best_score DESC, last_finished_at DESC
            LIMIT ?
        ''', (limit,)) as cursor:
            return await cursor.fetchall()