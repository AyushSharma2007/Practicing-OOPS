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
        self.tags = [] if tags is None else list(tags)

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
            f"{self.duration_sec!r}, {self.tags!r})"
        )

    def __str__(self) -> str:
        """Returns a formatted string displaying title, artist, and MM:SS duration."""
        return (
            f"{self.title} - {self.artist} "
            f"({(self.duration_sec // 60)}:{(self.duration_sec % 60):02d})"
        )

    def __eq__(self, other) -> bool:
        """Compares two tracks for equality by title, artist, and duration (ignores tags)."""
        if not isinstance(other, Track):
            return NotImplemented
        return (
            self.title == other.title
            and self.artist == other.artist
            and self.duration_sec == other.duration_sec
        )


class PodcastEpisode(Track):
    """Represents a numbered podcast episode, extending Track with an episode number.

    Attributes:
        title: The name of the episode.
        artist: The podcast host, creator, or network.
        tags: A list of descriptive labels associated with the episode.
    """

    def __init__(
        self, title: str, artist: str, duration_sec: int, episode_num: int, tags=None
    ) -> None:
        """Initializes a PodcastEpisode instance.

        Args:
            title: The name of the episode.
            artist: The podcast host, creator, or network.
            duration_sec: Episode length in seconds (must be > 0).
            episode_num: Sequential episode number (must be >= 1).
            tags: Optional iterable of string tags. Defaults to an empty list.

        Raises:
            ValueError: If duration_sec is <= 0 or episode_num is < 1.
        """
        super().__init__(title, artist, duration_sec, tags)
        self.episode_num = episode_num

    @property
    def episode_num(self) -> int:
        """int: Sequential episode number.

        Raises:
            ValueError: When set to a value less than 1.
        """
        return self._episode_num

    @episode_num.setter
    def episode_num(self, val: int) -> None:
        if val < 1:
            raise ValueError("Episode Number cant be less than 1!")
        self._episode_num = val

    @classmethod
    def from_string(cls, record: str) -> "PodcastEpisode":
        """Creates a PodcastEpisode instance from a pipe-delimited string.

        Args:
            record: A string formatted as "Title | Artist | MM:SS | EpisodeNum".

        Returns:
            A new instance of cls parsed from the record.

        Raises:
            ValueError: If the record format is invalid, duration <= 0, or episode_num < 1.
        """
        title, artist, duration, episode_num = [
            part.strip() for part in record.split("|")
        ]
        m, s = map(int, duration.split(":"))
        duration_sec = m * 60 + s
        return cls(title, artist, duration_sec, int(episode_num))

    def __str__(self) -> str:
        """Returns a formatted string prefixed with the episode number."""
        return f"Ep {self.episode_num}: {super().__str__()}"

    def __repr__(self) -> str:
        """Returns a multi-line diagnostic representation of the podcast episode."""
        return (
            f"[{type(self).__name__} #{self.episode_num}]\n"
            f"  title    : {self.title!r}\n"
            f"  artist   : {self.artist!r}\n"
            f"  duration : {self.duration_sec}s "
            f"({self.duration_sec // 60}:{self.duration_sec % 60:02d})\n"
            f"  tags     : {self.tags!r}"
        )

    def __eq__(self, other) -> bool:
        """Compares two podcast episodes for equality including episode number."""
        if not isinstance(other, PodcastEpisode):
            return NotImplemented

        return super().__eq__(other) and self.episode_num == other.episode_num


# --- PodcastEpisode Verification Checks ---

ep1 = PodcastEpisode("Memory Deep Dive", "Lex", 3605, 42)
ep2 = PodcastEpisode.from_string("Memory Deep Dive | Lex | 60:05 | 42")
ep3 = PodcastEpisode("Memory Deep Dive", "Lex", 3605, 43)
t_same = Track("Memory Deep Dive", "Lex", 3605)

# 1. Default tags isolation (inherited from Track.__init__)
ep1.tags.append("cs")
print(ep2.tags)                          # []

# 2. __str__ and __repr__ formatting
print(str(ep1))                          # Ep 42: Memory Deep Dive - Lex (60:05)
print(repr(ep1))
# [PodcastEpisode #42]
#   title    : 'Memory Deep Dive'
#   artist   : 'Lex'
#   duration : 3605s (60:05)
#   tags     : ['cs']

# 3. Inheritance & type relationships
print(isinstance(ep1, PodcastEpisode))   # True
print(isinstance(ep1, Track))            # True
print(type(ep1) is Track)                # False
print(issubclass(PodcastEpisode, Track)) # True

# 4. Equality (__eq__) & NotImplemented symmetry
print(ep1 == ep2)                        # True  (ignores tags)
print(ep1 is ep2)                        # False
print(ep1 == ep3)                        # False (different episode_num)
print(ep1 == "podcast")                  # False (must not crash)
print(ep1 == t_same)                     # True  (falls back to Track.__eq__)
print(t_same == ep1)                     # True

# 5. Validation & error checks (uncomment one at a time — all raise ValueError)
# PodcastEpisode("Bad Duration", "Lex", 0, 1)
# PodcastEpisode("Bad Episode", "Lex", 100, 0)
# ep1.episode_num = -3
# PodcastEpisode.from_string("Missing Episode | Lex | 10:00")
