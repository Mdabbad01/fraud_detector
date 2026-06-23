import pandas as pd

def load_data(path):
    """
    Load dataset from CSV file
    """
    df = pd.read_csv(path)

    print("Dataset Loaded Successfully")
    print("Shape:", df.shape)

    return df