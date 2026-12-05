import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dotenv import load_dotenv

# Импортируем твою логику и хранилище
from app.logic import search_inf
from app.storage import save_search_history

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Тестовые сообщения (вместо реальных чатов)
MOCK_MESSAGES = [
    {"channel": "IT_News", "text": "Новый релиз IT продуктов"},
    {"channel": "Finance", "text": "Курс доллара и IT сектор"},
    {"channel": "Chat", "text": "Купил кофе"},
    {"channel": "Python Chat", "text": "Изучаю Python и IT"},
]


# --- КЛАВИАТУРА С БЫСТРЫМИ КОМАНДАМИ ---
def get_main_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.button(text="Поиск IT")
    builder.button(text="Поиск Python")
    builder.button(text="Помощь")
    builder.adjust(2)  # По 2 кнопки в ряд
    return builder.as_markup(resize_keyboard=True)


# --- ОБРАБОТЧИК СТАРТА ---
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Привет! Я бот для поиска. Выбери быструю команду на клавиатуре или просто напиши слово.",
        reply_markup=get_main_keyboard()
    )


# --- ОБРАБОТЧИК КНОПКИ "ПОМОЩЬ" ---
@dp.message(F.text == "Помощь")
async def help_handler(message: types.Message):
    await message.answer(
        "Просто напиши любое слово (например, 'IT'), и я найду его в тестовых сообщениях.\n"
        "Или нажми на кнопки ниже для быстрого поиска."
    )


# --- ОБЩИЙ ОБРАБОТЧИК ТЕКСТА (И КНОПОК, И РУЧНОГО ВВОДА) ---
@dp.message()
async def search_handler(message: types.Message):
    # Если нажали кнопку "Поиск IT", берем слово "IT", иначе берем текст сообщения
    if message.text == "Поиск IT":
        query = "IT"
    elif message.text == "Поиск Python":
        query = "Python"
    else:
        query = message.text.strip()

    try:
        # Вызываем твою функцию поиска
        results = search_inf(MOCK_MESSAGES, query)

        # Сохраняем историю
        save_search_history(query, "history.txt")

        if not results:
            await message.answer(f"По запросу '{query}' ничего не найдено.")
        else:
            response = f"Найдено {len(results)} сообщений по запросу '{query}':\n\n"
            for r in results:
                response += f"[{r['channel']}] {r['text']}\n"
            await message.answer(response)

    except ValueError as e:
        await message.answer(f"Ошибка: {e}")


async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())