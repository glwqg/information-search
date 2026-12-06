import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# База всех сообщений
ALL_MESSAGES = []


def get_main_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.button(text="Поиск")
    builder.button(text="Поддержка")
    builder.adjust(2)  # Две кнопки в один ряд
    return builder.as_markup(resize_keyboard=True)


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Привет! Я работаю так:\n"
        "1. Добавь меня в нужные чаты и сделай админом.\n"
        "2. Напиши мне сюда любое слово для поиска.\n"
        "3. Я найду это во всех чатах, где я есть, и перешлю тебе сюда.",
        reply_markup=get_main_keyboard()
    )


@dp.message(F.text == "Поиск")
async def help_handler(message: types.Message):
    await message.answer("Просто напиши мне в личку любое слово, и я его поищу в твоих чатах.")


# --- НОВЫЙ ОБРАБОТЧИК ПОДДЕРЖКИ ---
@dp.message(F.text == "Поддержка")
async def support_handler(message: types.Message):
    # Ссылка на картинку (можно заменить на любую другую)
    photo_url = "https://ibb.co/0RWFL0ZG"

    await message.answer_photo(
        photo=photo_url,
        caption="попробуйте сами как-то решить, я не знаю чем поддержать️"
    )


# --- ЛОВИМ И СОХРАНЯЕМ СООБЩЕНИЯ ИЗ ГРУПП (БЕЗ ПЕРЕСЫЛКИ) ---
@dp.message(F.chat.type.in_({"group", "supergroup"}))
async def save_group_messages(message: types.Message):
    if message.text:
        ALL_MESSAGES.append({
            "chat_id": message.chat.id,
            "message_id": message.message_id,
            "text": message.text,
            "chat_title": message.chat.title,
            "sender": message.from_user.full_name if message.from_user else "Unknown"
        })
        if len(ALL_MESSAGES) > 5000:
            ALL_MESSAGES.pop(0)


# --- ПОИСК В ЛИЧКЕ ---
@dp.message(F.chat.type == "private")
async def search_in_private(message: types.Message):
    if message.text in ["Помощь", "/start", "Поддержка"]:
        return

    query = message.text.strip().lower()

    if not query:
        return

    found = [msg for msg in ALL_MESSAGES if query in msg["text"].lower()]

    if not found:
        await message.answer(f"По запросу '{query}' ничего не найдено. (В базе {len(ALL_MESSAGES)} сообщений)")
    else:
        await message.answer(f"🔍 Найдено {len(found)} сообщений. Пересылаю...")

        for msg in found[:10]:
            try:
                await bot.forward_message(
                    chat_id=message.from_user.id,
                    from_chat_id=msg["chat_id"],
                    message_id=msg["message_id"]
                )
            except Exception as e:
                await message.answer(f"Не смог переслать сообщение из '{msg['chat_title']}': {e}")


async def main():
    print("Бот запущен! Пиши ему в личку любое слово.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())