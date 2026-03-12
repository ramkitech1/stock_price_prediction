Stock Price Prediction System:
    The goal of this project is to build a Machine Learning model that predicts future stock prices based on historical stock data.
    The system analyzes historical market data and predicts the next day's closing stock price.

Dataset:
    The dataset contains historical stock market data downloaded from Yahoo Finance.
    The dataset will automatically download and save using the yfinance Python library while running the file "download_stock_data.py"
    Columns included:
            Date
            Open Price
            High Price
            Low Price
            Close Price
            Volume

Technologies Used:
    Python
    Pandas
    NumPy
    Scikit-learn
    Matplotlib
    Joblib
    yfinance

Project Workflow:
    Dataset Collection
        Historical stock data is downloaded from Yahoo Finance using the yfinance library.
    Data Preprocessing
        skipped first two columns from downloaded data set
        Converted Date column to datetime format
        Sorted dataset by date
        Removed missing values

Exploratory Data Analysis:
    Stock price trends are visualized using Matplotlib to understand market patterns.
Model Training:
    A Linear Regression model is used to predict stock closing prices.
Prediction System
    The trained model predicts the next day stock closing price using input features.


How to Run the Project:
   1)Install Dependencies
         pip install -r requirements.txt
   2)Download Stock Dataset
         python download_stock_data.py
   3)Train the Model
         python src/train_model.py
   4)predict next day stock price:
         python src/predict.py


