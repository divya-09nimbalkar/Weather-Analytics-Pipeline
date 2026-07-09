import os
from src.train import train_model

def test_train_model(tmp_path, monkeypatch):
    # Redirect model save path
    monkeypatch.chdir(tmp_path)

    # Run training
    train_model()

    # Check model file exists
    assert os.path.exists("models/weather_model.pkl")
