def load_to_csv(df, path: str):
    """Save processed data to CSV."""
    df.to_csv(path, index=False)
