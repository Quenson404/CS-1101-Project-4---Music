class Song:
    """Stores the information about one song."""
    def __init__(self, artists, album_name, track_name, popularity, duration_ms, instrumentalness, tempo, track_genre):
        self.artists = artists
        self.album_name = album_name
        self.track_name = track_name
        self.popularity = popularity
        self.duration_ms = duration_ms
        self.instrumentalness = instrumentalness
        self.tempo = tempo
        self.genre = track_genre


    def __str__(self):
        """Present the song in a reader-friendly way."""
        minutes = round(self.duration_ms / 60000, 1)
        return (f"{self.track_name} from {self.album_name} by {self.artists} is a {str(minutes)} minutes long song, "
                f"with {round(self.tempo,1)} BPM.")

