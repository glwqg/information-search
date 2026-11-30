def search_inf(messages, keyword, chat_filter=None):
    if not keyword or not keyword.strip() or not any(char.isalpha() for char in keyword):
        raise ValueError("Ошибка: Поисковый запрос пуст или не содержит букв.")
    results = []
    keyword_lower = keyword.lower()

    for msg in messages:
        if chat_filter and msg.get('channel') != chat_filter:
            continue
            
        if keyword_lower in msg.get('text', '').lower():
            results.append(msg)
    return results



