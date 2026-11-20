from datasets import load_spotify_dataset

def explore_data(df):
    """Explore the Spotify dataset in a standalone file"""
    print("--- 1. Shape (rows, columns) ---")
    print(df.shape)

    print("\n--- 2. Column names ---")
    print(list(df.columns))

    print("\n--- 3. First 5 rows ---")
    print(df.head())

    print("\n--- 4. Data types and non-null counts ---")
    print(df.info())

    print("\n--- 5. Summary statistics for numeric columns ---")
    print(df.describe())

if __name__ == "__main__":
    df = load_spotify_dataset()
    explore_data(df)