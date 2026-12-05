import sys
from app.logic import search_inf
from app.storage import save_search_history

# Тестовые данные (в будущем здесь будет загрузка из Telegram)
MOCK_MESSAGES = [
    {"channel": "IT_News", "text": "Новый релиз IT продуктов"},
    {"channel": "Finance", "text": "Курс доллара и IT сектор"},
    {"channel": "Chat", "text": "Купил кофе"}
]


def main():
    # Проверяем, что пользователь ввел слово для поиска
    if len(sys.argv) < 2:
        print('Использование: python main.py "слово_для_поиска"')
        return 2

    keyword = sys.argv[1]

    try:
        # 1. Ищем сообщения (вызываем логику)
        results = search_inf(MOCK_MESSAGES, keyword)

        # 2. Сохраняем историю поиска
        save_search_history(keyword, "history.txt")

        # 3. Выводим результат
        if not results:
            print(f"По запросу '{keyword}' ничего не найдено.")
        else:
            print(f"\nНайдено сообщений: {len(results)}")
            for msg in results:
                print(f"[{msg['channel']}] {msg['text']}")

    except ValueError as exc:
        print(f"Ошибка: {exc}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())