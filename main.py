from datasets import load_spotify_dataset

from UI_user_preferences import User
from recommender import Recommender



#Test the recommender
df = load_spotify_dataset()
rec = Recommender(df.to_dict("records"))

menu = ["pop", "rock", "hip-hop", "jazz", "classical", "k-pop",
        "country", "r-n-b", "indie", "electronic"]

user = User(menu)
user.get_name()
user.get_genre()
user.get_tempo()
user.get_duration()
user.get_vocals()

heard = []   # Laura's txt history will go here later
try:
    for song in rec.recommend(user.genre, user.get_prefs(), heard):
        print(song)
except ValueError as error:
    print(error)