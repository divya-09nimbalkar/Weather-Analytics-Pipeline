import pandas as pd
from src.extract import extract_csv

def test_extract_csv(tmp_path):
    # Create a temporary CSV
    test_file = tmp_path / "weather.csv"
    pd.DataFrame({
        "date": ["2024-01-01"],
        "temperature": [25],
        "humidity": [60],
        "rainfall": [5]
    }).to_csv(test_file, index=False)

    df = extract_csv(test_file)
    assert not df.empty
    assert "temperature" in df.columns
