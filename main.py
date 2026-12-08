#hello welcome to cs project4 main file

#test importing extracting data in the main file.
from datasets import load_spotify_dataset
from explore_data import explore_data
# explore_data(load_spotify_dataset())

#Test the recommender
from datasets import load_spotify_dataset
from recommender import Recommender

dataframe = load_spotify_dataset()
rows = dataframe.to_dict("records")   # turns the table into a list of dictionaries
recommendations = Recommender(rows)

prefs = {"tempo": 110, "duration_ms": 210000, "instrumentalness": 0}
heard = []
for song in recommendations.recommend("acoustic", prefs, heard):
    print(song)