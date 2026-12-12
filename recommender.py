import random
from song_output import Song

TEMPO_RANGE = 200
DURATION_RANGE = 540000

def match_rate(song, preferences):
    """Return a weighted match rate (percentage) between a song and the preferences."""
    tempo_diff = abs(song.tempo - preferences["tempo"]) / TEMPO_RANGE
    duration_diff = abs(song.duration_ms - preferences["duration_ms"]) / DURATION_RANGE
    instr_diff = abs(song.instrumentalness - preferences["instrumentalness"])
    return 0.4 * tempo_diff + 0.2 * duration_diff + 0.4 * instr_diff


class Recommender:
    """Holds many Song objects and recommends songs that match a user's preferences."""

    def __init__(self, rows):
        """Extract useful data, build Song objects from the dataset rows, and group them by genre/."""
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


    def recommend(self, genre, preferences, already_heard, how_many=5):
        """Return a list of Song objects from the genre that best match preferences.
        Songs whose 'track_name's are in already_heard are skipped.
        Raise ValueError if the genre is unknown or no songs are left.
        """
        if genre not in self.by_genre:
            raise ValueError("Unknown genre: " + genre)

        scored = []
        seen = set()
        for song in self.by_genre[genre]:
            key = song.track_name + " by " + song.artists
            if song.track_name in already_heard or key in seen:
                continue
            seen.add(key)
            scored.append((match_rate(song, preferences), -song.popularity, len(scored), song))

        if len(scored) == 0:
            raise ValueError("No new songs left in this genre.")

        scored.sort()
        top_ten_match= scored[:10]
        exact_num_of_wanted_songs= min(how_many, len(top_ten_match))
        chosen = random.sample(top_ten_match, exact_num_of_wanted_songs)
        results = []
        for item in chosen:
            results.append(item[3])
        return results


    def total_tempo(self, songs):
        """Add up the tempo of a list of Song objects using recursion."""
        if len(songs) == 0:
            return 0
        return songs[0].tempo + self.total_tempo(songs[1:])


    def average_tempo(self, songs):
        """Return the average tempo of a list of Song objects."""
        if len(songs) == 0:
            return 0
        return round(self.total_tempo(songs) / len(songs), 1)