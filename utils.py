import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def preprocess(text):
    return text.lower().strip()