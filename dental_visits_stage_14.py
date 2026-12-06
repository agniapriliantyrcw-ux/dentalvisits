# === Stage 14: Постраничный вывод ===
# Project: DentalVisits
from typing import List, Dict, Any


class Pagination:
    def __init__(self, page: int, page_size: int, total: int = 0):
        if page < 1:
            page = 1
        if page_size < 1:
            page_size = 1
        self.page = page
        self.page_size = page_size
        self.total = total
        self.total_pages = self._compute_total_pages()

    def _compute_total_pages(self) -> int:
        if self.total <= 0:
            return 0
        return (self.total + self.page_size - 1) // self.page_size

    def is_valid(self) -> bool:
        return 0 < self.page <= self.total_pages

    def has_next(self) -> bool:
        return self.page < self.total_pages

    def has_prev(self) -> bool:
        return self.page > 1

    def next_page(self) -> int:
        return self.page + 1 if self.has_next() else self.page

    def prev_page(self) -> int:
        return self.page - 1 if self.has_prev() else self.page

    def offset(self) -> int:
        return (self.page - 1) * self.page_size

    def to_dict(self) -> Dict[str, int]:
        return {
            "page": self.page,
            "page_size": self.page_size,
            "total": self.total,
            "total_pages": self.total_pages,
            "offset": self.offset(),
            "has_next": self.has_next(),
            "has_prev": self.has_prev(),
        }
