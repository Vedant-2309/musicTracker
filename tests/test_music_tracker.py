from lib.music_tracker import MusicTracker

def test_if_list_is_empty():
    tracker = MusicTracker()
    assert tracker.list_tracks() == []

def test_if_one_track_added():
    tracker = MusicTracker()
    tracker.add_track("My own summer (Shove it)")

    assert tracker.list_tracks() == ["My own summer (Shove it)"]

def test_if_multiple_tracks_added():
    tracker = MusicTracker()
    tracker.add_track("My own summer (Shove it)")
    tracker.add_track("Rosemary")
    tracker.add_track("Milk of madonna")


    assert tracker.list_tracks() == ["My own summer (Shove it)", "Rosemary", "Milk of madonna"]