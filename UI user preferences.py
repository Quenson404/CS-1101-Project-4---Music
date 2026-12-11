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
        self.all_popularities = ap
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
    def get_genre(self, g):
        valid = False
        while not valid:
            g = input(f'What is your preferred genre?: ')
            try:
                if g in self.by_genre: # must include code that accesses the database that searches through accepted genres
                    valid = True
            except ValueError:
                print(f'That was not a genre found in our dataset! Try again: ')
        return g

    """gets the users preferred tempo"""
    def get_tempo(self, t):
        valid = False
        while not valid:
            try:
                t = float(input(f'What is your preferred tempo range?:')) # doing a tempo range??
                if t in self.all_tempos: # must include code that accesses the database that searches through accepted tempos, could access through def get_genres(self) in recommender
                    valid = True
            except ValueError:
                print(f'That was not a valid tempo! Type again: ')
        return t

    """gets the users preferred duration"""
    def get_duration(self, d):
        valid = False
        while not valid:
            try:
                d = float(input(f'What is your preferred duration?: '))
                if d in self.all_durations:
                    valid = True
            except ValueError:
                print(f'That was not a duration! Please select a valid duration: ')
        return d

    """gets the users preferred popularity"""
    def get_popularity(self, p):
        valid = False
        while not valid:
            try:
                p = int(input(f'what is your preferred popularity?:'))
                if p in self.all_popularities:
                    valid = True
            except ValueError:
                print(f'That was not a popularity! Please select a valid number between 0-100')
        return p

song = Song(["track_name"], ["artists"], ["album_name"],
                ["track_genre"], ["popularity"],
            ["duration_ms"], ["tempo"], ["instrumentalness"])




