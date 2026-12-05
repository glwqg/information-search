import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dotenv import load_dotenv

from app.logic import search_inf
from app.storage import save_search_history

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Расширенная база сообщений
MOCK_MESSAGES = [
    {"channel": "IT_News", "text": "Вышел новый релиз Python 3.13 с улучшенной производительностью"},
    {"channel": "IT_News", "text": "Microsoft представила обновление для Visual Studio Code"},
    {"channel": "Python Chat", "text": "Как вам новая библиотека для работы с ИИ? Python рулит!"},
    {"channel": "Python Chat", "text": "Ошибка в коде: не могу импортировать модуль, помогите"},
    {"channel": "DevOps", "text": "Настроил Docker и Kubernetes, всё летает"},
    {"channel": "Finance", "text": "Курс доллара вырос на 2% за неделю"},
    {"channel": "Finance", "text": "Акции IT-сектора показывают рекордный рост"},
    {"channel": "Analytics", "text": "Собрал данные по продажам за квартал, нужен дашборд"},
    {"channel": "Analytics", "text": "Как лучше визуализировать данные: Tableau или Power BI?"},
    {"channel": "University", "text": "Завтра дедлайн по курсовой работе, кто сдал?"},
    {"channel": "University", "text": "Лекция по алгоритмизации перенесена на четверг"},
    {"channel": "Study Chat", "text": "Ищу конспекты по Git, может у кого есть?"},
    {"channel": "Study Chat", "text": "Сдал экзамен по программированию на отлично!"},
    {"channel": "News", "text": "Сегодня в городе открылась новая IT-конференция"},
    {"channel": "News", "text": "Погода на выходные обещает быть солнечной"},
    {"channel": "Memes", "text": "Когда код работает, но ты не знаешь почему"},
    {"channel": "Memes", "text": "Мой кот опять наступил на клавиатуру и удалил проект"},
    {"channel": "Coffee Chat", "text": "Купил кофе, теперь готов свернуть горы"},
]


def get_main_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.button(text="Поиск")
    builder.button(text="Помощь")
    builder.button(text="Старт")
    builder.adjust(3)  # Три кнопки в один ряд
    return builder.as_markup(resize_keyboard=True)


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Привет! Я бот-поисковик. Напиши любое слово для поиска или используй кнопки ниже.",
        reply_markup=get_main_keyboard()
    )


@dp.message(F.text == "Помощь")
async def help_handler(message: types.Message):
    await message.answer(
        "Я ищу слова в тестовой базе сообщений.\n"
        "Просто напиши слово (например, 'Python', 'Дедлайн', 'Код', 'Доллар', 'Кот') и отправь."
    )


@dp.message(F.text == "Старт")
async def restart_handler(message: types.Message):
    # Просто вызываем стартовое сообщение
    await start_handler(message)


@dp.message(F.text == "Поиск")
async def search_button_handler(message: types.Message):
    await message.answer("Введи слово, которое хочешь найти:")


@dp.message()
async def search_handler(message: types.Message):
    query = message.text.strip()

    try:
        results = search_inf(MOCK_MESSAGES, query)
        save_search_history(query, "history.txt")

        if not results:
            await message.answer(f"По запросу '{query}' ничего не найдено. Попробуй другое слово.")
        else:
            response = f"🔍 Найдено {len(results)} сообщений по запросу '{query}':\n\n"
            for r in results:
                response += f"[{r['channel']}] {r['text']}\n\n"
            await message.answer(response)

    except ValueError as e:
        await message.answer(f"Ошибка: {e}")


async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())