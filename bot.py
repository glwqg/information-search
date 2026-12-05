import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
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


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Привет! Напиши слово, и я поищу его в тестовых сообщениях.")


@dp.message()
async def search_handler(message: types.Message):
    query = message.text.strip()

    try:
        # Вызываем твою функцию поиска
        results = search_inf(MOCK_MESSAGES, query)

        # Сохраняем историю
        save_search_history(query, "history.txt")

        if not results:
            await message.answer(f"По запросу '{query}' ничего не найдено.")
        else:
            response = f"Найдено {len(results)} сообщений:\n\n"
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