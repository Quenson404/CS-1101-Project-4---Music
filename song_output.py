
# user_filename =
# username_file = open()

class Song:
    """Stores the information about one song."""

    def __init__(self, track_name, artists, album_name, genre, popularity, duration_ms, tempo, instrumentalness):
        self.track_name = track_name
        self.artists = artists
        self.album_name = album_name
        self.genre = genre
        self.popularity = popularity
        self.duration_ms = duration_ms
        self.tempo = tempo
        self.instrumentalness = instrumentalness


    def __str__(self):
        """Present the song in a reader-friendly way."""
        minutes = round(self.duration_ms / 60000, 1)
        matched_song = f"{self.track_name} from {self.album_name} by {self.artists} is a {str(minutes)} minutes long song, with {round(self.tempo,1)} BPM."

        return matched_song

