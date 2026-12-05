import os


def save_search_history(keyword: str, filepath: str) -> None:
    """
    Сохраняет поисковый запрос в файл.
    Если файла нет, он будет создан.
    """
    # Проверяем, существует ли папка для файла, и создаем её, если нет
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)

    # Открываем файл в режиме добавления ("a") и пишем туда слово
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(keyword + "\n")