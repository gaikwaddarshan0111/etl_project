import pandas as pd 


def extract_from_csv(filepath):
    print("Extracting data from {filepath}")
    return pd.read_csv(filepath)