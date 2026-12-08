import random
from song_output import Song

TEMPO_RANGE = 200
DURATION_RANGE = 540000

class Recommender:
    """Holds many Song objects and recommends songs that match a user's preferences."""

    def __init__(self, rows):
        """Clean the data, build Song objects from the dataset rows and group them by genre."""
        self.by_genre = {}
        for row in rows:
            if type(row["track_name"]) != str or type(row["artists"]) != str or type(row["album_name"]) != str:
                continue
            if row["tempo"] <= 0:
                continue
            if row["duration_ms"] < 60000 or row["duration_ms"] > 600000:
                continue
            song = Song(row["track_name"], row["artists"], row["album_name"],
                        row["track_genre"], row["popularity"],
                        row["duration_ms"], row["tempo"], row["instrumentalness"])
            if song.genre not in self.by_genre:
                self.by_genre[song.genre] = []
            self.by_genre[song.genre].append(song)

    def get_genres(self):
        """Return a list of valid music genre appeared."""
        return list(self.by_genre.keys())

