# === Stage 17: Избранное ===
# Project: DentalVisits
import datetime


class FavoriteFlag:
    """Пометка избранного для визита."""

    def __init__(self, enabled=False):
        self.enabled = enabled

    def toggle(self):
        self.enabled = not self.enabled

    def is_favorite(self):
        return self.enabled


class FavoriteManager:
    """Хранит и управляет избранными визитами."""

    def __init__(self):
        self._favorites = set()

    def add_favorite(self, visit_id):
        self._favorites.add(visit_id)

    def remove_favorite(self, visit_id):
        self._favorites.discard(visit_id)

    def is_favorite(self, visit_id):
        return visit_id in self._favorites

    def toggle_favorite(self, visit_id):
        if self.is_favorite(visit_id):
            self.remove_favorite(visit_id)
        else:
            self.add_favorite(visit_id)

    def get_favorites(self):
        return list(self._favorites)

    def set_favorite(self, visit_id, enabled):
        if enabled:
            self.add_favorite(visit_id)
        else:
            self.remove_favorite(visit_id)
