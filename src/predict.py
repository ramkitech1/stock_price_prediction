import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "stock_model.pkl"

model = joblib.load(MODEL_PATH)

def predict_price(open_price, high, low, volume):

    data = [[open_price, high, low, volume]]

    prediction = model.predict(data)

    return prediction[0]


if __name__ == "__main__":

    price = predict_price(150, 155, 149, 120000)

    print("Predicted Next Day Price:", price)