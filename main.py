from datasets import load_spotify_dataset
from UI_user_preferences import User
from recommender import Recommender

def main():
    df = load_spotify_dataset()
    rec = Recommender(df.to_dict("records"))

    menu = [
        "pop", "rock", "hip-hop", "jazz", "classical",
        "k-pop", "country", "r-n-b", "indie", "electronic",
    ]

    user = User(menu)
    user.get_username()
    user.get_genre()
    user.get_tempo()
    user.get_duration()
    user.get_vocals()
    name_file = user.get_filename()

    heard = []

    while True:
        try:
            for song in rec.recommend(user.genre, user.get_prefs(), heard):
                print(song)
                heard.append(song)
                with open(name_file, "r", encoding="utf-8") as unique_user_file:
                    existing_content = unique_user_file.read()
                if song.track_name not in existing_content:
                    with open(name_file, "a", encoding="utf-8") as unique_user_file:
                        unique_user_file.write(f"{song.track_name}\n")

            user.get_individual_file()

        except ValueError as error:
            print(error)

        while True:
            choice = input(
                "\nWhat would you like to do next?\n"
                "[1] Get 5 more songs with current preferences\n"
                "[2] Change preferences and start over\n"
                "[3] Quit\n"
                "Enter 1, 2, or 3: "
            ).strip()

            if choice == "1":
                break
            elif choice == "2":
                user.get_genre()
                user.get_tempo()
                user.get_duration()
                user.get_vocals()
                heard.clear()
                break
            elif choice == "3":
                print("Goodbye! Promise me you're gonna listen to them.")
                return
            else:
                print("Invalid choice, please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()