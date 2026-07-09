import pandas as pd

def transform_weather(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and enrich weather data."""
    df = df.dropna()
    df["date"] = pd.to_datetime(df["date"])
    df["day_of_week"] = df["date"].dt.day_name()
    return df
