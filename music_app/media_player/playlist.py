"""Playlist container for managing collections of media items."""

from .media import Track


class Playlist:
    """Represents a named, ordered collection of Track and PodcastEpisode objects."""

    def __init__(self, name: str, items=None) -> None:
        """Initializes a Playlist instance.

        Args:
            name: The display name of the playlist (must be a non-empty string).
            items: Optional iterable of Track (or subclass) objects to populate
                the playlist with. Defaults to an empty playlist.

        Raises:
            TypeError: If name is not a string or any item is not a Track instance.
            ValueError: If name is blank/whitespace or items contains duplicates.
        """
        self.name = name
        self._items: list[Track] = []
        if items is not None:
            for item in items:
                self.add(item)

    @property
    def name(self) -> str:
        """str: The stripped display name of the playlist.

        Raises:
            TypeError: When set to a non-string value.
            ValueError: When set to an empty or whitespace-only string.
        """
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
        """int: Total duration of all items in the playlist, in seconds (read-only)."""
        total = 0
        for item in self._items:
            total += item.duration_sec
        return total

    def add(self, item: Track) -> None:
        """Appends a validated Track or PodcastEpisode to the playlist.

        Args:
            item: The Track (or subclass) instance to add.

        Raises:
            TypeError: If item is not an instance of Track.
            ValueError: If an equal item already exists in the playlist.
        """
        if not isinstance(item, Track):
            raise TypeError("Incorrect type of input given!")
        if item in self._items:
            raise ValueError("Track already exists!")
        self._items.append(item)

    def remove(self, title: str) -> Track:
        """Removes and returns the first item matching the given title.

        Args:
            title: The title to match (case-insensitive, surrounding whitespace ignored).

        Returns:
            The removed Track (or subclass) instance.

        Raises:
            ValueError: If no item with a matching title is found.
        """
        for index, ti in enumerate(self._items):
            if title.strip().lower() == ti.title.strip().lower():
                return self._items.pop(index)
        raise ValueError("Title not found!")

    def filter_by_tag(self, tag: str) -> list[Track]:
        """Returns all items that contain the specified tag.

        Args:
            tag: The tag to filter by (case-insensitive, whitespace trimmed).

        Returns:
            A new list of matching Track instances, or an empty list if none match.
        """
        target = tag.strip().lower()
        match = []
        for item in self._items:
            for t in item.tags:
                if t.strip().lower() == target:
                    match.append(item)
                    break
        return match

    def search(self, query: str) -> list[Track]:
        """Searches items by substring match across title and artist.

        Args:
            query: Case-insensitive search text. Blank or whitespace-only queries
                return an empty list.

        Returns:
            A new list of matching Track instances without modifying the playlist.
        """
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
        """Returns a formatted multi-line summary of the playlist and its items."""
        sec = self.total_duration
        fmin, fsec = sec // 60, sec % 60
        lines = [f"{self.name} ({len(self._items)} items | {fmin}:{fsec:02d})"]
        for index, ti in enumerate(self._items, start=1):
            lines.append(f"  {index}. {ti}")
        return "\n".join(lines)

    def __repr__(self) -> str:
        """Returns a concise developer representation showing name and item count."""
        return f"{type(self).__name__}(name={self.name!r}, items={len(self)})"

    def __len__(self) -> int:
        """Returns the number of items in the playlist."""
        return len(self._items)

    def __iter__(self):
        """Returns an iterator over the items in the playlist."""
        return iter(self._items)

    def __contains__(self, item) -> bool:
        """Checks whether an item exists in the playlist."""
        return item in self._items

    def __getitem__(self, key: int):
        """Returns the item or slice at the specified index."""
        return self._items[key]