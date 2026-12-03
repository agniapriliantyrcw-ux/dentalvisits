# === Stage 13: Теги ===
# Project: DentalVisits
class VisitTag:
    """Теги для визита: добавление, удаление и поиск по тегу."""

    def __init__(self, tag_name):
        self.tag_name = tag_name
        self._tags = set()

    def add_tag(self, tag_name):
        if tag_name:
            self._tags.add(tag_name)

    def remove_tag(self, tag_name):
        self._tags.discard(tag_name)

    def get_tags(self):
        return list(self._tags)

    def search_by_tag(self, tag_name):
        return tag_name in self._tags

    def __str__(self):
        return "VisitTags: " + ", ".join(self._tags)
