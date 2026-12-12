class User:
    """Makes class for user preferences."""

    def __init__(self, genres):
        """'Genres' is the list of genre names the user is allowed to pick."""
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
        print("It's time to choose your username! A valid username should have at least 5 characters.")
        while True:
            username = input("Username: ").strip()
            used_usernames = open("recorded_usernames.txt", 'r')
            if username == "":
                print("Please type a valid username.")
            elif len(list(username)) < 5:
                print("Hey, your username is too short. Please create a username with at least 5 characters.")
            elif username in used_usernames.read():
                returning_user = input("Oops, we've seen this username before!"
                                       "\nIf that's you, type 'Yes', if it's not you, type 'No': ")
                if returning_user == 'Yes' or returning_user == "yes":
                    used_usernames.close()
                    used_usernames = open("recorded_usernames.txt", 'a')
                    self.username = username
                    used_usernames.close()
                    return username
                else:
                    print("""Type another valid username.""")
            else:
                used_usernames.close()
                used_usernames = open("recorded_usernames.txt", 'a')
                self.username = username
                used_usernames.write(f"{username}\n")
                used_usernames.close()
                return username


    def get_filename(self):
        """Build the file and the filename according to the username of the user."""
        with open("users_with_file.txt", "a"):
            pass
        with open("users_with_file.txt", "r") as list_file:
            users_with_file = list_file.read().split("\n")
        self.filename = self.username + ".txt"
        if self.username not in users_with_file:
            with open(self.filename, "a"):
                pass
            with open("users_with_file.txt", "a") as list_file:
                list_file.write(f"{self.username}\n")
        return self.filename


    def get_individual_file(self):
        """Print the full user's file with all the past songs recommended."""
        unique_file = input(f"\nYay!!! Your songs have been saved to our database and now you "
                            f"have your own song diary with all the songs we recommended to you. \nThe best part: it "
                            f"is updated every time you use the same username and receive songs recommendations.\n"
                            f"\nWould you like to see your individual file now? Type 'Yes' or 'No': ").strip().lower()
        if unique_file == "yes":
            print("\nHere is your personal diary!\n")
            print("========================================")
            print(".・゜゜・ ♫ ・゜゜・.・゜゜・ ♫ ・゜゜・.")
            print(f"Heeeeey {self.username}!! Welcome to your personal song diary.<3")
            print("Check out every song we've picked for you!")
            print(".・゜゜・ ♫ ・゜゜・.・゜゜・ ♫ ・゜゜・.")
            with open(self.get_filename(), "r") as unique_user_diary:
                for line in unique_user_diary:
                    print(line.strip())
            print(".・゜゜・ ♫ ・゜゜・.・゜゜・ ♫ ・゜゜・.")
            print(f"That's all for now, {self.username}! Come back soon for more songs!!")
            print("========================================")
        elif unique_file == "no":
            print("Okay! See you soon ;)")
        else:
            print("Oops, please input only 'yes' or 'no'.")


    def get_genre(self):
        """Get the users preferred genre."""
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
        """Get the users preferred tempo."""
        while True:
            try:
                t = float(input("Preferred tempo in BPM (40-240)? "))
                if t < 40 or t > 240:
                    raise ValueError
                self.tempo = t
                return t
            except ValueError:
                print("Please type a number between 40 and 240.")


    def get_duration(self):
        """Get the users preferred duration."""
        while True:
            try:
                minutes = float(input("Preferred song length in minutes (1-10)? "))
                if minutes < 1 or minutes > 10:
                    raise ValueError
                self.duration_ms = minutes * 60000
                return self.duration_ms
            except ValueError:
                print("Please type a number between 1 and 10.")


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


    def get_heard_songs(self):
        """Return the list of song names already saved in this user's file."""
        heard = []
        try:
            with open(self.filename, "r") as user_file:
                for line in user_file:
                    heard.append(line.strip())
        except FileNotFoundError:
            pass
        return heard


    def get_next_choice(self):
        """Ask what to do next. If the answer is invalid, call itself again."""
        choice = input(
            "\nWhat would you like to do next?\n"
            "[1] Get 5 more songs with current preferences\n"
            "[2] Change preferences and start over\n"
            "[3] Quit\n"
            "Enter 1, 2, or 3: ").strip()
        if choice == "1" or choice == "2" or choice == "3":
            return choice
        print("Invalid choice, please enter 1, 2, or 3.")
        return self.get_next_choice()