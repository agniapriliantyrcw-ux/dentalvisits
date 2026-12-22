# === Stage 19: Смена статуса ===
# Project: DentalVisits
ALLOWED_TRANSITIONS = {
    "new": {"scheduled", "cancelled", "completed", "no_show"},
    "scheduled": {"completed", "cancelled", "rescheduled", "no_show"},
    "completed": set(),
    "cancelled": set(),
    "rescheduled": {"scheduled", "completed", "cancelled", "no_show"},
    "no_show": set(),
}

VALID_STATUSES = set(ALLOWED_TRANSITIONS.keys())


class VisitStatusError(Exception):
    pass


class Visit:
    def __init__(self, date, doctor, cost, status="new", reason=None):
        if status not in VALID_STATUSES:
            raise VisitStatusError(f"Недопустимый статус визита: {status!r}")
        self.date = date
        self.doctor = doctor
        self.cost = cost
        self.status = status
        self.reason = reason

    def update_status(self, new_status, reason=None):
        if new_status not in VALID_STATUSES:
            raise VisitStatusError(f"Недопустимый целевой статус: {new_status!r}")
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise VisitStatusError(
                f"Переход из '{self.status}' в '{new_status}' не разрешён"
            )
        self.status = new_status
        self.reason = reason
        return self

    def __repr__(self):
        return (
            f"Visit(date={self.date!r}, doctor={self.doctor!r}, "
            f"cost={self.cost!r}, status={self.status!r}, reason={self.reason!r})"
        )


def apply_visit_status(visit, new_status, reason=None):
    return visit.update_status(new_status, reason)
