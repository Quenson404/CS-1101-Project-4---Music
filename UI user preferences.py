from song_output import Song

class User:
    """makes class for user preferences """

    """stores a user and their music preferences """
    def __init__(self, n, g, t, d, p, byg, ad, ap, at): # might have too many attributes
        self.name = n
        self.genre = g
        self.tempo = t
        self.duration = d
        self.popularity = p
        self.by_genre = byg # accessing dictionary with songs sorted by genre
        self.all_durations = ad # accessing list of all song durations
        self.all_popularity = ap
        self.all_tempos = at


    """gets the users name"""
    def get_name(self, n):
        valid = False
        n = input(f'What is your full name?: ')
        while not valid:
            try:
                valid = True
            except ValueError:
                print(f'That was not a string! Try again.')
        n_list = n.split(" ")
        first_name = n_list[0]
        last_name = n_list[-1]
        return n

    """gets the users preferred genre"""
    def get_genre(self):
        print("Genres you can pick from:")
        for genre in self.genre:
            print("  " + genre)
        while True:
            try:
                g = input("What is your preferred genre? ").strip().lower()
                if g not in self.genre:
                    raise ValueError
                self.genre = g
                return g
            except ValueError:
                print("That genre is not in the list. Try again.")

    """gets the users preferred tempo"""
    def get_tempo(self):
        while True:
            try:
                t = float(input("Preferred tempo in BPM (40-240)? "))
                if t < 40 or t > 240:
                    raise ValueError
                self.tempo = t
                return t
            except ValueError:
                print("Please type a number between 40 and 240.")


    """gets the users preferred duration"""
    def get_duration(self, d):
        while True:
            try:
                minutes = float(input("Preferred song length in minutes (1-10)? "))
                if minutes < 1 or minutes > 10:
                    raise ValueError
                self.duration_ms = minutes * 60000
                return self.duration_ms
            except ValueError:
                print("Please type a number between 1 and 10.")

    """gets the users preferred popularity"""
    def get_popularity(self, p):
        valid = False
        while not valid:
            try:
                p = int(input(f'what is your preferred popularity?:'))
                if p in self.all_popularities:
                    valid = False
            except ValueError:
                print(f'That was not a popularity! Please select a valid number between 0-100')
        return p

song = Song(["track_name"], ["artists"], ["album_name"],
                ["track_genre"], ["popularity"],
            ["duration_ms"], ["tempo"], ["instrumentalness"])




