import os
import kagglehub
from kagglehub import KaggleDatasetAdapter
import pandas as pd

DATASET_HANDLE = "maharshipandya/-spotify-tracks-dataset"
FILE_NAME = "dataset.csv"


def load_spotify_dataset() -> pd.DataFrame:
    # dataset is already downloaded
    dataset_dir = kagglehub.dataset_download(DATASET_HANDLE)
    csv_path = os.path.join(dataset_dir, FILE_NAME)

    # use panda to read the CSV file first
    if os.path.exists(csv_path):
        return pd.read_csv(csv_path)

    # if panda doesn't work, use kagglehub adapter
    return kagglehub.dataset_load(
        KaggleDatasetAdapter.PANDAS,
        DATASET_HANDLE,
        FILE_NAME,
    )


if __name__ == "__main__":
    df = load_spotify_dataset()
    print("Downloaded successfully! The number of songs in the sets and their characters are as follows: ", df.shape)
    print("First 5 records:")
    print(df.head())