class Track:
    """Represents a single music track with validated duration and optional tags.

    Attributes:
        title: The name of the track.
        artist: The performing artist or band.
        tags: A list of descriptive labels associated with the track.
    """

    def __init__(self, title: str, artist: str, duration_sec: int, tags=None) -> None:
        """Initializes a Track instance.

        Args:
            title: The name of the track.
            artist: The performing artist or band.
            duration_sec: Track length in seconds (must be > 0).
            tags: Optional iterable of string tags. Defaults to an empty list.

        Raises:
            ValueError: If duration_sec is less than or equal to 0.
        """
        self.title = title
        self.artist = artist
        self.duration_sec = duration_sec
        self.tags = [] if tags == None else list(tags)

    @property
    def duration_sec(self) -> int:
        """int: Track length in seconds.

        Raises:
            ValueError: When set to a value less than or equal to 0.
        """
        return self._duration_sec

    @duration_sec.setter
    def duration_sec(self, durasec: int) -> None:
        if durasec <= 0:
            raise ValueError("Duration of track cant be <= 0!")
        self._duration_sec = durasec

    @classmethod
    def from_string(cls, record: str) -> "Track":
        """Creates a Track instance from a pipe-delimited string.

        Args:
            record: A string formatted as "Title | Artist | MM:SS".

        Returns:
            A new instance of cls parsed from the record.

        Raises:
            ValueError: If the record format is invalid or duration is <= 0.
        """
        title, artist, duration = [part.strip() for part in record.split("|")]
        m, s = map(int, duration.split(":"))
        duration_sec = m * 60 + s
        return cls(title, artist, duration_sec)

    def __repr__(self) -> str:
        """Returns an unambiguous developer representation of the track."""
        return (
            f"Track({self.title!r}, {self.artist!r}, "
            f"{self._duration_sec!r}, {self.tags!r})"
        )

    def __str__(self) -> str:
        """Returns a formatted string displaying title, artist, and MM:SS duration."""
        return (
            f"{self.title} - {self.artist} "
            f"({(self._duration_sec // 60)}:{(self._duration_sec % 60):02d})"
        )

    def __eq__(self, other) -> bool:
        """Compares two tracks for equality by title, artist, and duration (ignores tags)."""
        if not isinstance(other, Track):
            return NotImplemented
        return (
            self.title == other.title
            and self.artist == other.artist
            and self._duration_sec == other._duration_sec
        )


# Check

t1 = Track("Blinding Lights", "The Weeknd", 200)
t2 = Track.from_string("Blinding Lights | The Weeknd | 3:20")
t3 = Track("Intro", "Daft Punk", 65)

t1.tags.append("driving")
print(t2.tags)  # []  (must stay empty)

print(str(t1))  # Blinding Lights - The Weeknd (3:20)
print(str(t3))  # Intro - Daft Punk (1:05)
print(repr(t1))  # Track('Blinding Lights', 'The Weeknd', 200, ['driving'])

print(t1 == t2)  # True
print(t1 is t2)  # False
print(t1 == "song")  # False

# Both lines below should raise ValueError when uncommented:
# Track("Bad Track", "Artist", 0)
# t1.duration_sec = -15
