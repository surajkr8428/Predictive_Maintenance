"""Small utility functions used in notebooks and scripts."""

import pandas as pd


def load_csv(path: str) -> pd.DataFrame:
    """Simple helper to load CSV with pandas and show shape."""
    df = pd.read_csv(path)
    print(f"Loaded {path} with shape {df.shape}")
    return df
