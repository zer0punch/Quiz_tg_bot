from aiogram import types
from aiogram.utils.keyboard import InlineKeyboardBuilder

def generate_options_keyboard(answer_options: list[str]):
    # Создаем сборщика клавиатур типа Inline
    builder = InlineKeyboardBuilder()

    # В цикле создаем Inline-кнопки с вариантами ответов
    for idx, option in enumerate(answer_options):
        builder.add(
            types.InlineKeyboardButton(
                # Текст на кнопке — вариант ответа
                text=option,
                # Если вариант правильный — right_answer, иначе wrong_answer
                callback_data=f"answer:{idx}"
            )
        )

    # Располагаем кнопки в один столбец
    builder.adjust(1)

    # Возвращаем клавиатуру
    return builder.as_markup()