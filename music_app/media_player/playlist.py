from .media import Track


class Playlist:
    def __init__(self, name: str, items=None) -> None:
        self.name = name
        self._items: list[Track] = []
        if items is not None:
            for item in items:
                self.add(item)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, na: str) -> None:
        if not isinstance(na, str):
            raise TypeError("Name should be a string!")
        if not na.strip():
            raise ValueError("Name cant be empty!")
        self._name = na.strip()

    @property
    def total_duration(self) -> int:
        total = 0
        for item in self._items:
            total += item.duration_sec
        return total

    def add(self, item: Track) -> None:
        if not isinstance(item, Track):
            raise TypeError("Incorrect type of input given!")
        if item in self._items:
            raise ValueError("Track already exists!")
        self._items.append(item)

    def remove(self, title: str) -> Track:
        for index, ti in enumerate(self._items):
            if title.strip().lower() == ti.title.strip().lower():
                return self._items.pop(index)
        raise ValueError("Title not found!")

    def filter_by_tag(self, tag: str) -> list[Track]:
        target = tag.strip().lower()
        match = []
        for item in self._items:
            for t in item.tags:
                if t.strip().lower() == target:
                    match.append(item)
                    break
        return match

    def search(self, query: str) -> list[Track]:
        match = []
        cleaned_query = query.strip().lower()
        if not cleaned_query:
            return []

        for item in self._items:
            if (
                cleaned_query in item.artist.strip().lower()
                or cleaned_query in item.title.strip().lower()
            ):
                match.append(item)

        return match

    def __str__(self) -> str:
        sec = self.total_duration
        fmin, fsec = sec // 60, sec % 60
        lines = [f"{self.name} ({len(self._items)} items | {fmin}:{fsec:02d})"]
        for index, ti in enumerate(self._items, start=1):
            lines.append(f"  {index}. {ti}")
        return "\n".join(lines)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, items={len(self)})"

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __contains__(self, item) -> bool:
        return item in self._items

    def __getitem__(self, key: int):
        return self._items[key]
