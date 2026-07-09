import pandas as pd

def extract_csv(path: str) -> pd.DataFrame:
    """Load raw weather CSV."""
    return pd.read_csv(path)
