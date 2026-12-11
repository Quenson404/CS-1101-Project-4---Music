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
        self.individual_file = ""

    def get_username(self):
        """Ask for the full name until the user types something."""
        used_usernames = open("recorded_usernames.txt", 'a')
        used_usernames.close()
        while True:
            username = input("""It's time to choose your username! A valid username should have at least 5 characters.
              """).strip()
            used_usernames = open("recorded_usernames.txt", 'r')
            if username == "":
                print("Please type a valid username.")
            elif len(list(username)) < 5:
                print("""Hey, your username is too short. Please create a username with at least 5 characters.  """)
            elif username in used_usernames.read():
                returning_user = input("""Ops, we've seen this username before! If that's you, type 'Yes', if it's not 
                 you, type 'No' """)
                if returning_user == 'Yes' or returning_user == "yes":
                    used_usernames.close()
                    used_usernames = open("recorded_usernames.txt", 'a')
                    self.username = username
                    used_usernames.close()
                    return username
                else:
                    print("""Type another valid username: """)
            else:
                used_usernames.close()
                used_usernames = open("recorded_usernames.txt", 'a')
                self.username = username
                used_usernames.write(f"{username}\n")
                used_usernames.close()
                return username


    def get_filename(self):
        """Builds the file and the filename according to the username of the user."""
        usernames_with_file = open("users_with_file.txt", 'a')
        usernames_with_file.close()
        usernames_with_file = open("users_with_file.txt", 'r')
        if self.username not in usernames_with_file.read():
            usernames_with_file.close()
            user_filename = self.username + ".txt"
            user_file = open(user_filename, 'a')
            user_file.write("========================================\n")
            user_file.write(f".・゜゜・ ♫ ・゜゜・.・゜゜・ ♫ ・゜゜・.\n")
            user_file.write(f"Heeeeey {self.username}!! Welcome to your personal song diary\n")
            user_file.write(f"Check out every song we've picked for you!\n")
            user_file.write(f".・゜゜・ ♫ ・゜゜・.・゜゜・ ♫ ・゜゜・.\n")
            user_file.close()
            self.filename = user_filename
            usernames_with_file = open("users_with_file.txt", 'a')
            usernames_with_file.write(f"{self.username}\n")
            return self.filename
        else:
            user_filename = self.username + ".txt"
            self.filename = user_filename
            return self.filename



    def get_individual_file(self):
        """Prints the full user's file with all the past songs recommended"""
        unique_file = input(f"\nYay!!! Your songs have been saved to our database and now you "
                            f"have your own song diary with all the songs we recommended to you. \nThe best part: it"
                            f"is updated every time you use the same username and receive songs recommendations. \n"
                            f"Would you like to see your individual file now? Type 'Yes' or 'No'.")
        if unique_file == 'yes' or unique_file == "Yes":
            unique_user_diary = open(self.get_filename(), 'r')
            for line in unique_user_diary.readlines():
                print(line.strip())


        elif unique_file == 'no' or unique_file == "No":
            print(f"Okay! See you soon ;)")

        else:
            print(f"Ops, please input only 'yes or 'no'. ")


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




