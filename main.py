from datasets import load_spotify_dataset
from UI_user_preferences import User
from recommender import Recommender



#Test the recommender
df = load_spotify_dataset()
rec = Recommender(df.to_dict("records"))

menu = ["pop", "rock", "hip-hop", "jazz", "classical", "k-pop",
        "country", "r-n-b", "indie", "electronic"]

user = User(menu)
user.get_username()
user.get_genre()
user.get_tempo()
user.get_duration()
user.get_vocals()
name_file = user.get_filename()

heard = []   # Laura's txt file will go here later
try:
    for song in rec.recommend(user.genre, user.get_prefs(), heard):
        print(song)
        unique_user_file = open(name_file, 'r')
        if song.track_name in unique_user_file.read():
            unique_user_file.close()
        else:
            unique_user_file.close()
            unique_user_file = open(name_file, 'a')
            unique_user_file.write(f"{song.track_name}\n")
            unique_user_file.close()
    user.get_individual_file()

except ValueError as error:
    print(error)
