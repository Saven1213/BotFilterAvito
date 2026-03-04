from urllib.parse import quote_plus


def build_avito_url(
    model: str,
    city: str,
    memory: str | None = None,
    state: str | None = None,
    color: str | None = None,
) -> str:
    """
    Генерирует ссылку поиска Avito через параметр q=

    :param model: Модель (например "iphone 13")
    :param city: Город (например "moskva" или "all")
    :param memory: Память (например "256 gb")
    :param condition: Состояние (например "отличное")
    :param color: Цвет (например "зеленый")
    :return: Готовый URL
    """

    
    parts = [model]

    if memory:
        parts.append(memory)

    if state:
        parts.append(state)

    if color:
        parts.append(color)

    # Объединяем в строку
    search_query = " ".join(parts)

    # Кодируем пробелы и спецсимволы
    encoded_query = quote_plus(search_query)

    # Собираем итоговый URL
    url = f"https://www.avito.ru/{city}?q={encoded_query}"

    return url