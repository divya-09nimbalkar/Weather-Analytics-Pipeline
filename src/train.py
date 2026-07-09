import joblib
from sklearn.linear_model import LinearRegression
from src.extract import extract_csv
from src.transform import transform_weather

def train_model():
    df = extract_csv("data/raw/weather.csv")
    df = transform_weather(df)

    X = df[["temperature", "humidity"]]
    y = df["rainfall"]

    model = LinearRegression()
    model.fit(X, y)

    joblib.dump(model, "models/weather_model.pkl")
    print("✅ Weather model trained and saved.")

if __name__ == "__main__":
    train_model()
