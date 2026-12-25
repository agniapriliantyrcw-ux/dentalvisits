# === Stage 20: История изменений ===
# Project: DentalVisits
from datetime import datetime


class VisitHistoryEntry:
    def __init__(self, changed_field, old_value, new_value, changed_at=None):
        self.changed_field = changed_field
        self.old_value = old_value
        self.new_value = new_value
        self.changed_at = changed_at or datetime.now()

    def to_dict(self):
        return {
            "field": self.changed_field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "changed_at": self.changed_at.isoformat(),
        }


class VisitHistory:
    def __init__(self):
        self._entries = []

    def record(self, field, old_value, new_value, changed_at=None):
        entry = VisitHistoryEntry(field, old_value, new_value, changed_at)
        self._entries.append(entry)
        return entry

    def to_list(self):
        return [entry.to_dict() for entry in self._entries]

    def __len__(self):
        return len(self._entries)


def create_visit_history():
    return VisitHistory()


def record_change(history, field, old_value, new_value, changed_at=None):
    return history.record(field, old_value, new_value, changed_at)


def get_history(history):
    return history.to_list()
