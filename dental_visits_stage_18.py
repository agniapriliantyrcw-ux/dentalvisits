# === Stage 18: Статусы записей ===
# Project: DentalVisits
from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class VisitStatus(Enum):
    SCHEDULED = "запланирован"
    IN_PROGRESS = "в процессе"
    COMPLETED = "завершён"
    CANCELLED = "отменён"


TRANSITIONS = {
    VisitStatus.SCHEDULED: {
        VisitStatus.IN_PROGRESS,
        VisitStatus.CANCELLED,
    },
    VisitStatus.IN_PROGRESS: {
        VisitStatus.COMPLETED,
        VisitStatus.CANCELLED,
    },
    VisitStatus.COMPLETED: set(),
    VisitStatus.CANCELLED: set(),
}


@dataclass
class Visit:
    visit_id: str
    patient_name: str
    procedure_name: str
    doctor_name: str
    visit_date: date
    cost: float
    status: VisitStatus = VisitStatus.SCHEDULED

    def transition(self, new_status: VisitStatus) -> bool:
        if new_status in TRANSITIONS[self.status]:
            self.status = new_status
            return True
        return False

    def status_history(self):
        return [self.status]
