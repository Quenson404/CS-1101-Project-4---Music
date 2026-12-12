from datasets import load_spotify_dataset
from UI_user_preferences import User
from recommender import Recommender

def main():
    df = load_spotify_dataset()
    rec = Recommender(df.to_dict("records"))

    menu = ["pop", "rock", "hip-hop", "jazz", "classical", "k-pop", "country", "r-n-b", "indie", "electronic"]

    user = User(menu)
    user.get_username()
    user.get_genre()
    user.get_tempo()
    user.get_duration()
    user.get_vocals()
    name_file = user.get_filename()

    heard = user.get_heard_songs()

    running = True
    while running:
        try:
            songs = rec.recommend(user.genre, user.get_prefs(), heard)
            print("\nFollowing are the five songs that you will probably like:")
            for song in songs:
                print(song)
                heard.append(song.track_name)
                with open(name_file, "a") as unique_user_file:
                    unique_user_file.write(f"{song.track_name}\n")
            print(f"\nThe average tempo of these songs is {rec.average_tempo(songs)} BPM.")
            user.get_individual_file()
        except ValueError as error:
            print(error)
        choice = user.get_next_choice()
        if choice == "2":
            user.get_genre()
            user.get_tempo()
            user.get_duration()
            user.get_vocals()
        elif choice == "3":
            print("Goodbye! Promise me you're gonna listen to them.")
            running = False


if __name__ == "__main__":
    main()