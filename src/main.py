from src.extract import extract_csv
from src.transform import transform_weather
from src.load import load_to_csv
from src.train import train_model

def run_pipeline():
    print("🌦️ Starting Weather Analytics Pipeline...")
    raw_path = "data/raw/weather.csv"
    processed_path = "data/processed/weather_clean.csv"

    df = extract_csv(raw_path)
    print(f"Loaded {len(df)} rows from raw data.")

    df_clean = transform_weather(df)
    print("Transformation complete.")

    load_to_csv(df_clean, processed_path)
    print(f"✅ Processed file saved to {processed_path}")

    train_model()

if __name__ == "__main__":
    run_pipeline()
