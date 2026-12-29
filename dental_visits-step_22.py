# === Stage 22: Скользящее среднее ===
# Project: DentalVisits
from collections import deque


class MovingAverageCalculator:
    """Расчёт скользящего среднего по числовому показателю визитов.

    Показатель берётся из списка визитов, каждый из которых может нести
    произвольное числовое значение (стоимость, длительность и т. п.).
    """

    def __init__(self, window_size: int):
        if window_size <= 0:
            raise ValueError("Размер окна скользящего среднего должен быть положительным")
        self.window_size = window_size
        self._values = deque(maxlen=window_size)
        self._sum = 0

    def feed(self, visit, key: str) -> float:
        """Подаёт очередной визит и возвращает текущее скользящее среднее."""
        value = self._extract_value(visit, key)
        self._values.append(value)
        self._sum += value

        if len(self._values) == self.window_size:
            self._sum -= self._values[0]

        if not self._values:
            raise ValueError("Недостаточно данных для расчёта скользящего среднего")
        return self._sum / len(self._values)

    @staticmethod
    def _extract_value(visit: dict, key: str):
        if not isinstance(visit, dict):
            raise TypeError("Визит должен быть словарём")
        if key not in visit:
            raise KeyError(f"Визит не содержит ключ '{key}'")
        value = visit[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"Поле '{key}' должно быть числом")
        return value

    def average(self) -> float:
        """Текущее скользящее среднее без добавления новых значений."""
        if not self._values:
            raise ValueError("Недостаточно данных для расчёта скользящего среднего")
        return self._sum / len(self._values)

    def snapshot(self) -> list:
        """Копия текущих значений в окне."""
        return list(self._values)

    def reset(self) -> None:
        self._values.clear()
        self._sum = 0

    def history(self, count: int = 5) -> list:
        """История расчётов скользящего среднего за последние значения."""
        results = []
        for _ in range(count):
            try:
                results.append(self.average())
            except ValueError:
                break
        return results
