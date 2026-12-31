# === Stage 23: Аномальные значения ===
# Project: DentalVisits
from statistics import mean, stdev

class OutlierDetector:
    def __init__(self, k=2.0):
        self.k = k

    def detect(self, visits):
        costs = [v.cost for v in visits if isinstance(v.cost, (int, float))]
        if len(costs) < 2:
            return []
        med = self._median(costs)
        mad = self._median([abs(c - med) for c in costs])
        if mad == 0:
            threshold = med + self.k * stdev(costs) if stdev(costs) > 0 else med
        else:
            threshold = med + self.k * 1.4826 * mad
        return [v for v in visits if isinstance(v.cost, (int, float)) and abs(v.cost - med) > threshold]

    def _median(self, values):
        ordered = sorted(values)
        n = len(ordered)
        if n % 2 == 1:
            return ordered[n // 2]
        return (ordered[n // 2 - 1] + ordered[n // 2]) / 2


def find_anomalous_visits(visits, k=2.0):
    detector = OutlierDetector(k)
    return detector.detect(visits)
