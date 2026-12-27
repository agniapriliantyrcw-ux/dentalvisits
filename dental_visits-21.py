# === Stage 21: Просмотр истории ===
# Project: DentalVisits
def format_visit_history(visit: dict) -> str:
    """Формирует компактную строку истории визита."""
    status_map = {
        "planned": "План.",
        "completed": "Готово",
        "cancelled": "Отмен.",
        "in_progress": "В ход",
    }
    status_label = status_map.get(visit.get("status", ""), visit.get("status", ""))
    procedure = visit.get("procedure", "")
    date = visit.get("date", "")
    doctor = visit.get("doctor", "")
    cost = visit.get("cost", 0)
    warranty = visit.get("warranty", "")
    if warranty:
        warranty_part = f" Гарантия {warranty}"
    else:
        warranty_part = ""
    return (
        f"Визит от {date} • {procedure} • Врач: {doctor} • "
        f"Стоимость: {cost} руб. • Статус: {status_label}{warranty_part}"
    )


def summarize_visit_history(visits: list) -> str:
    """Собирает историю визитов в связный текст."""
    if not visits:
        return "История визитов пуста."
    lines = []
    for index, visit in enumerate(visits, start=1):
        line = f"[{index}] {format_visit_history(visit)}"
        lines.append(line)
    return "\n".join(lines)
