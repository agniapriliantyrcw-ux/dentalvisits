# === Stage 16: Массовое обновление ===
# Project: DentalVisits
from datetime import date


def preview_updates(visits, conditions, updates):
    matched, updated, skipped = [], [], []
    for visit in visits:
        if all(visit.get(field) == value for field, value in conditions.items()):
            matched.append(visit)
            if visit.get("status") != updates.get("status"):
                updated.append(visit)
            else:
                skipped.append(visit)
    return matched, updated, skipped


def apply_updates(visits, conditions, updates):
    for visit in visits:
        if all(visit.get(field) == value for field, value in conditions.items()):
            for key, value in updates.items():
                visit[key] = value
    return visits


def format_preview(matched, updated, skipped):
    preview = []
    preview.append("Предварительный просмотр изменений:")
    preview.append(f"Найдено по условию: {len(matched)}")
    preview.append(f"Изменится статус: {len(updated)}")
    preview.append(f"Уже в нужном статусе: {len(skipped)}")
    preview.append("")
    for visit in updated:
        preview.append(
            f"  {visit.get('date')} | {visit.get('doctor')} | "
            f"{visit.get('cost')} | {visit.get('status')} -> "
            f"{updates.get('status')}"
        )
    return "\n".join(preview)


def apply_preview(visits, conditions, updates):
    matched, updated, skipped = preview_updates(visits, conditions, updates)
    apply_updates(visits, conditions, updates)
    return matched, updated, skipped


if __name__ == "__main__":
    visits = [
        {"date": date(2024, 1, 15), "doctor": "Иванов", "cost": 5000, "status": "запланирован"},
        {"date": date(2024, 2, 20), "doctor": "Петров", "cost": 8000, "status": "запланирован"},
        {"date": date(2024, 3, 5), "doctor": "Сидоров", "cost": 3000, "status": "выполнен"},
    ]
    conditions = {"status": "запланирован"}
    updates = {"status": "выполнен"}
    print(format_preview(*apply_preview(visits, conditions, updates)))
