# === Stage 15: Поиск дубликатов ===
# Project: DentalVisits
def normalize_value(value):
    return (
        value.strip().lower()
        if isinstance(value, str)
        else value
    )


def normalize_date(value):
    if value is None:
        return ""
    text = normalize_value(value)
    if not text:
        return ""
    candidates = [text]
    candidates.append(text.replace(".", " ").replace("-", " ").replace("/", " "))
    tokens = candidates[0].split()
    for candidate in candidates:
        parts = candidate.split()
        if len(parts) == 3:
            candidates.append(" ".join(parts))
    for candidate in candidates:
        try:
            return datetime.datetime.strptime(candidate, "%d %b %Y").date()
        except (ValueError, TypeError):
            continue
    return ""


def normalize_doctor(value):
    text = normalize_value(value)
    if not text:
        return ""
    return " ".join(text.split())


def normalize_cost(value):
    if value is None:
        return 0
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0


def normalize_status(value):
    if value is None:
        return ""
    return normalize_value(value)


def normalize_visit(visit):
    if visit is None:
        return ""
    return (
        normalize_date(getattr(visit, "date", None)),
        normalize_doctor(getattr(visit, "doctor", None)),
        normalize_cost(getattr(visit, "cost", None)),
        normalize_status(getattr(visit, "status", None)),
    )


def find_duplicate_visits(visits):
    if not visits:
        return []
    normalized = [normalize_visit(visit) for visit in visits]
    seen = {}
    for index, signature in enumerate(normalized):
        if signature in seen:
            previous = seen[signature]
            if previous < index:
                seen[signature] = (previous, index)
        else:
            seen[signature] = index
    duplicates = []
    for signature, (first, second) in seen.items():
        if first is not None and second is not None and first != second:
            duplicates.append((first, second))
    return duplicates


def is_duplicate_pair(visit_a, visit_b):
    return normalize_visit(visit_a) == normalize_visit(visit_b)
