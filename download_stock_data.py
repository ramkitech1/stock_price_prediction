import yfinance as yf
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


DATASET_DIR = BASE_DIR / "dataset"
DATASET_DIR.mkdir(exist_ok=True)


FILE_PATH = DATASET_DIR / "stock_data.csv"


ticker = "AAPL"

data = yf.download(
    ticker,
    start="2018-01-01",
    end="2024-01-01"
)

data.to_csv(FILE_PATH)

print("Dataset downloaded successfully!")
print("Saved at:", FILE_PATH)
print(data.head())