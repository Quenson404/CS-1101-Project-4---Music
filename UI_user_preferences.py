class User:
    """makes class for user preferences """

    def __init__(self, genres):
        """genres is the list of genre names the user is allowed to pick."""
        self.username = ""
        self.genre = ""
        self.tempo = 0
        self.duration_ms = 0
        self.instrumentalness = 0
        self.genres = genres
        self.filename = ""

    def get_username(self):
        """Ask for the full name until the user types something."""
        uppercase_characters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
                                'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        numbers = [0,1,2,3,4,5,6,7,8,9]
        while True:
            username = input("""It's time to choose your username! A valid username should have at least 5 characters, including"
                             "at least one upper-case character and at least one number.""").strip()
            if username == "":
                print("Please type a valid username.")
            elif len(username) < 5:
                print("""Hey, your username is too short. Please create a username with at least 5 characters.""")
            elif uppercase_characters not in username:
                print("""Sorry, you don't have an uppercase character in your username. Please write a username"
                      "with at least one uppercase character.""")
            elif numbers not in username:
                print("""Ops, looks like you don't have a number in your username. Please create a username that
                includes at least one number.""")
            else:
                self.username = username
                return username

    def get_filename(self):
        """Builds the file and the filename according to the username of the user."""
        user_filename = self.username + ".txt"
        user_file = open(user_filename, 'a')
        user_file.write("========================================\n")
        user_file.write(f".・゜゜・ ♫ ・゜゜・.・゜゜・ ♫ ・゜゜・.\n")
        user_file.write(f"Welcome to {self.username}'s song diary\n")
        user_file.write(f"Check out every song we've picked for you!\n")
        user_file.write(f".・゜゜・ ♫ ・゜゜・.・゜゜・ ♫ ・゜゜・.\n")
        user_file.close()
        self.filename = user_filename

    def get_genre(self):
        """gets the users preferred genre"""
        print("Genres you can pick from:")
        for genre in self.genres:
            print("  " + genre)
        while True:
            try:
                g = input("What is your preferred genre? ").strip().lower()
                if g not in self.genres:
                    raise ValueError
                self.genre = g
                return g
            except ValueError:
                print("That genre is not in the list. Try again.")


    def get_tempo(self):
        """gets the users preferred tempo"""
        while True:
            try:
                t = float(input("Preferred tempo in BPM (40-240)? "))
                if t < 40 or t > 240:
                    raise ValueError
                self.tempo = t
                return t
            except ValueError:
                print("Please type a number between 40 and 240.")
        self.filename = ""

    def get_duration(self):
        """gets the users preferred duration"""
        while True:
            try:
                minutes = float(input("Preferred song length in minutes (1-10)? "))
                if minutes < 1 or minutes > 10:
                    raise ValueError
                self.duration_ms = minutes * 60000
                return self.duration_ms
            except ValueError:
                print("Please type a number between 1 and 10.")


    # def get_popularity(self, p):
    #     """gets the users preferred popularity"""
    #     valid = False
    #     while not valid:
    #         try:
    #             p = int(input(f'what is your preferred popularity?:'))
    #             if p in self.all_popularities:
    #                 valid = False
    #         except ValueError:
    #             print(f'That was not a popularity! Please select a valid number between 0-100')
    #     return p

# song = Song(["track_name"], ["artists"], ["album_name"],
#                 ["track_genre"], ["popularity"],
#             ["duration_ms"], ["tempo"], ["instrumentalness"])

    def get_vocals(self):
        """Ask whether the user wants vocals (0) or instrumental music (1)."""
        while True:
            answer = input("Type 1 for songs with vocals, 2 for instrumental: ").strip()
            if answer == "1":
                self.instrumentalness = 0
                return 0
            elif answer == "2":
                self.instrumentalness = 1
                return 1
            else:
                print("Please type 1 or 2.")

    def get_prefs(self):
        """Return the preferences as the dictionary that Recommender.recommend needs."""
        return {"tempo": self.tempo,
                "duration_ms": self.duration_ms,
                "instrumentalness": self.instrumentalness}




