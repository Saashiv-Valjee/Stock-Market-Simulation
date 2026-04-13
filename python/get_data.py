import os
import pandas as pd
import yfinance as yf

# configs
CONFIG_PATH = "config/assets.txt"
DATA_DIR = "data"
OUTPUT_FILE = "data/prices.csv"
START_DATE = "2015-01-01"
END_DATE = "2024-12-31"
DEBUG = True
direct = os.getcwd()
CONFIG_PATH = os.path.join(direct, CONFIG_PATH)
DATA_PATH = os.path.join(direct, DATA_DIR)
OUTPUT_FILE = os.path.join(direct, OUTPUT_FILE)


# get tickers from config/assets
def load_tickers(path):
    print(path)
    tickers = []
    with open(path, "r") as f:
        for line in f:
            tickers.append(line.strip())
            if DEBUG:
                print(f"DEBUG: in load_tickers; loading {line.strip()}")
    return tickers

def download_prices(tickers):
    if DEBUG:
        print(f"DEBUG: in download_prices; downloading data for: {tickers}")

    # maybe later, could add in specific intervals
    data = yf.download(
        tickers,
        start=START_DATE,
        end=END_DATE,
        auto_adjust=True,
        progress=True
    )
    
    prices = data["Close"]
    return prices

# classic
def clean_data(df):
    df = df.dropna()
    return df

# no point in calling every run
def save_data(df, directory, filename):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    df.to_csv(path)
    if DEBUG:
        print(f"DEBUG: in save_data; Shape: {df.shape}")
        print(f"DEBUG: in save_data; Saved to: {path}")


def main():
    tickers = load_tickers(CONFIG_PATH)
    
    if len(tickers) == 0:
        raise ValueError("No tickers found in config file.")
    
    prices = download_prices(tickers)
    prices = clean_data(prices)
    print("AAAAAAAAAAAAAAAAAAAAAAAA", DATA_PATH)
    save_data(prices, DATA_PATH, OUTPUT_FILE)

    print("\nPreview:")
    print(prices.head())

if __name__ == "__main__":
    main()