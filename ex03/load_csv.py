import pandas as pd


def load_csv(path: str) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.

    Parameters:
    path (str): The file path to the CSV file.

    Returns:
    pd.DataFrame: The loaded DataFrame.
    """
    data = pd.read_csv(path)
    print(f"Loading dataset of dimensions {data.shape}")
    return data
