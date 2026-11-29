# === Stage 11: Текстовый поиск ===
# Project: DentalVisits
def highlight_visit(text, query, highlight_char='*'):
    """Подсвечивает совпадения query в тексте символом highlight_char.

    Поиск без учёта регистра. Совпадения замещаются символом подсветки.
    """
    if not query:
        return text
    query_lower = query.lower()
    text_lower = text.lower()
    result = []
    start = 0
    while True:
        index = text_lower.find(query_lower, start)
        if index == -1:
            result.append(text[start:])
            break
        result.append(text[start:index])
        result.append(highlight_char * len(query))
        start = index + len(query)
    return ''.join(result)


def find_visits(visits, query):
    """Поиск визитов по текстовым полям без учёта регистра.

    Текстовые поля: врач и статус. Результаты содержат подсвеченные строки.
    """
    if not query:
        return []
    query_lower = query.lower()
    matches = []
    for visit in visits:
        doctor = visit.get('doctor', '')
        status = visit.get('status', '')
        date = visit.get('date', '')
        cost = visit.get('cost', '')
        if (query_lower in doctor.lower()
                or query_lower in status.lower()
                or query_lower in date.lower()
                or query_lower in str(cost).lower()):
            highlighted = {
                'date': highlight_visit(date, query),
                'doctor': highlight_visit(doctor, query),
                'status': highlight_visit(status, query),
                'cost': highlight_visit(str(cost), query),
            }
            matches.append(highlighted)
    return matches


if __name__ == '__main__':
    sample_visits = [
        {'date': '2024-01-15', 'doctor': 'Иванов', 'status': 'завершён', 'cost': 5000},
        {'date': '2024-02-03', 'doctor': 'Петрова', 'status': 'в ожидании', 'cost': 8000},
        {'date': '2024-03-20', 'doctor': 'Сидоров', 'status': 'отменён', 'cost': 3000},
    ]

    print('=== Поиск: иванов ===')
    for match in find_visits(sample_visits, 'ИВАНОВ'):
        print(match)

    print('\n=== Поиск: ожидание ===')
    for match in find_visits(sample_visits, 'ожидание'):
        print(match)

    print('\n=== Поиск: 2024-03 ===')
    for match in find_visits(sample_visits, '2024-03'):
        print(match)

    print('\n=== Поиск: пусто ===')
    for match in find_visits(sample_visits, ''):
        print(match)
