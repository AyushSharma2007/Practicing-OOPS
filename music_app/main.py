"""Verification suite for the media_player package."""

from media_player import Playlist, PodcastEpisode, Track


def main() -> None:
    # 1. Empty playlist + display dunders
    empty_pl = Playlist("Empty")
    assert len(empty_pl) == 0
    assert not empty_pl  # bool() falls back to __len__() != 0
    assert empty_pl.total_duration == 0
    assert str(empty_pl) == "Empty (0 items | 0:00)"
    assert repr(empty_pl) == "Playlist(name='Empty', items=0)"

    # 2. Mixed Track + PodcastEpisode playlist
    t1 = Track("Blinding Lights", "The Weeknd", 200, tags=["Synth", "Driving"])
    t2 = Track.from_string("Starboy | The Weeknd | 3:50")
    ep1 = PodcastEpisode("Memory Deep Dive", "Lex", 3605, 42, tags=["Tech", "driving"])

    pl = Playlist("  Late Night  ", [t1, ep1])
    assert pl.name == "Late Night"
    assert len(pl) == 2
    assert pl.total_duration == 3805

    # 3. Container protocol (__getitem__, __contains__, __iter__)
    assert pl[0] == t1
    assert pl[-1] == ep1
    assert pl[0:2] == [t1, ep1]
    assert t1 in pl
    assert t2 not in pl
    assert [item.title for item in pl] == ["Blinding Lights", "Memory Deep Dive"]

    # 4. __str__ & __repr__ (polymorphism in action)
    expected_str = (
        "Late Night (2 items | 63:25)\n"
        "  1. Blinding Lights - The Weeknd (3:20)\n"
        "  2. Ep 42: Memory Deep Dive - Lex (60:05)"
    )
    assert str(pl) == expected_str
    assert repr(pl) == "Playlist(name='Late Night', items=2)"
    print(pl)

    # 5. add(), filter_by_tag(), and search() (non-mutating queries)
    pl.add(t2)
    assert len(pl) == 3
    assert pl.total_duration == 4035

    assert pl.filter_by_tag("DRIVING") == [t1, ep1]
    assert pl.filter_by_tag("jazz") == []
    assert pl.search("weeknd") == [t1, t2]
    assert pl.search("deep") == [ep1]
    assert pl.search("   ") == []
    assert len(pl) == 3  # queries must not mutate the playlist

    # 6. remove() (case-insensitive + returns removed item)
    removed = pl.remove("blinding lights")
    assert removed == t1
    assert len(pl) == 2
    assert pl.total_duration == 3835

    # 7. Validation & error guards
    try:
        Playlist("   ")
        raise AssertionError("Blank name should have raised ValueError")
    except ValueError:
        pass

    try:
        Playlist(123)
        raise AssertionError("Non-string name should have raised TypeError")
    except TypeError:
        pass

    try:
        pl.total_duration = 100
        raise AssertionError("total_duration should be read-only")
    except AttributeError:
        pass

    try:
        pl.add("not a track")
        raise AssertionError("Invalid type should have raised TypeError")
    except TypeError:
        pass

    try:
        # Different object with identical metadata tests __eq__ + __contains__
        pl.add(Track("Starboy", "The Weeknd", 230))
        raise AssertionError("Duplicate track should have raised ValueError")
    except ValueError:
        pass

    try:
        pl.remove("nonexistent song")
        raise AssertionError("Missing title should have raised ValueError")
    except ValueError:
        pass

    print("\nAll checks passed!")


if __name__ == "__main__":
    main()