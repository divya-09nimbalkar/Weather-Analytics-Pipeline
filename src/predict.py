import joblib
import pandas as pd
from src.transform import transform_weather

def predict(df: pd.DataFrame):
    model = joblib.load("models/weather_model.pkl")
    df = transform_weather(df)
    X = df[["temperature", "humidity"]]
    return model.predict(X)
