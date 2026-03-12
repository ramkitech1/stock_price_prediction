import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from preprocess import load_data

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "stock_data.csv"
MODEL_PATH = BASE_DIR / "model" / "stock_model.pkl"


df = load_data(DATA_PATH)


X = df[["Open", "High", "Low", "Volume"]]


y = df["Close"]


split = int(len(df) * 0.8)

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]


model = LinearRegression()
model.fit(X_train, y_train)


pred = model.predict(X_test)

mse = mean_squared_error(y_test, pred)
rmse = np.sqrt(mse)

print("MSE:", mse)
print("RMSE:", rmse)


joblib.dump(model, MODEL_PATH)


plt.figure(figsize=(10,5))
plt.plot(y_test.values, label="Actual Price")
plt.plot(pred, label="Predicted Price")
plt.legend()
plt.title("Stock Price Prediction")
plt.savefig(BASE_DIR / "graphs" / "stock_prediction.png")

print("Model saved successfully")