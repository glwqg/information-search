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

# ВСТАВЬ СЮДА СВОЙ ID (число от @userinfobot)
MY_USER_ID = 719576993

# Глобальный список для хранения ВСЕХ сообщений из всех чатов
ALL_MESSAGES = []


def get_main_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.button(text="Помощь")
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True)


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Привет! Я работаю так:\n"
        "1. Добавь меня в нужные чаты и сделай админом.\n"
        "2. Напиши мне сюда любое слово (например, 'Python' или 'информация').\n"
        "3. Я найду это во всех чатах, где я есть, и перешлю тебе сюда.",
        reply_markup=get_main_keyboard()
    )


@dp.message(F.text == "Помощь")
async def help_handler(message: types.Message):
    await message.answer("Просто напиши мне в личку любое слово, и я его поищу в твоих чатах.")


# --- ЛОВИМ ВСЕ СООБЩЕНИЯ ИЗ ГРУПП (где бот админ) ---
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


# --- ОБРАБОТКА ПОИСКА В ЛИЧКЕ (ЛЮБОЙ ТЕКСТ) ---
@dp.message(F.chat.type == "private")
async def search_in_private(message: types.Message):
    # Игнорируем кнопку "Помощь" и команды
    if message.text in ["Помощь", "/start"]:
        return

    query = message.text.strip().lower()

    if not query:
        return

    # Ищем по всем сохраненным сообщениям
    found = [msg for msg in ALL_MESSAGES if query in msg["text"].lower()]

    if not found:
        await message.answer(f"По запросу '{query}' ничего не найдено.")
    else:
        await message.answer(f"🔍 Найдено {len(found)} сообщений. Пересылаю...")

        for msg in found[:10]:
            try:
                await bot.forward_message(
                    chat_id=MY_USER_ID,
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