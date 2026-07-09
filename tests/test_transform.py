import pandas as pd
from src.transform import transform_weather

def test_transform_weather():
    df = pd.DataFrame({
        "date": ["2024-01-01"],
        "temperature": [25],
        "humidity": [60],
        "rainfall": [5]
    })
    df_clean = transform_weather(df)
    assert "day_of_week" in df_clean.columns
    assert df_clean["day_of_week"].iloc[0] == "Monday"
