# === Stage 12: Поиск по нескольким словам ===
# Project: DentalVisits
def parse_search_query(query: str) -> dict:
    """Разбор поискового запроса: извлечение ключевых слов и исключений.

    Ключевые слова собираются из токенов, не начинающихся с «-».
    Исключения (префикс «-») убираются из результатов.
    """
    tokens = query.replace("-", " -").split()
    words = []
    excludes = []
    for token in tokens:
        if token.startswith("-"):
            excludes.append(token[1:].strip())
        elif token:
            words.append(token)
    return words, excludes


def match_visit(visit: dict, words: list, excludes: list) -> bool:
    """Проверка соответствия одного визита заданному набору слов и исключений."""
    text = " ".join(
        str(visit.get(field, "")) for field in ("date", "doctor", "cost", "status")
    ).lower()
    words = [w.strip().lower() for w in words if w.strip()]
    excludes = [e.strip().lower() for e in excludes if e.strip()]
    if any(word not in text for word in words):
        return False
    if any(exclude in text for exclude in excludes):
        return False
    return True


def search_visits(visits: list, query: str) -> list:
    """Поиск визитов по нескольким словам с поддержкой исключений через «-»."""
    words, excludes = parse_search_query(query)
    if not words:
        return list(visits)
    return [visit for visit in visits if match_visit(visit, words, excludes)]


if __name__ == "__main__":
    sample = [
        {"date": "2024-01-05", "doctor": "Иванов", "cost": 5000, "status": "завершён"},
        {"date": "2024-02-10", "doctor": "Петров", "cost": 8000, "status": "назначен"},
        {"date": "2024-03-15", "doctor": "Иванов", "cost": 12000, "status": "завершён"},
    ]
    print(search_visits(sample, "Иванов"))
    print(search_visits(sample, "Иванов -Петров"))
    print(search_visits(sample, "завершён"))
