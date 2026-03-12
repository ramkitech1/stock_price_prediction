import pandas as pd

def load_data(path):

   
    df = pd.read_csv(path, skiprows=2)

   
    df.columns = ["Date", "Close", "High", "Low", "Open", "Volume"]

   
    df["Date"] = pd.to_datetime(df["Date"])

    
    df = df.sort_values("Date")

   
    df = df.dropna()

    return df