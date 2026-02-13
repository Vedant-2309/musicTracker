class MusicTracker:

    def __init__(self):
        self.tracks = []
    
    def add_track(self, track_name):
        self.tracks.append(track_name)
    
    def list_tracks(self):
        return self.tracks

# tracker = MusicTracker()

# tracker.add_track("Deftones")

# print(tracker.list_tracks())