import os
import urllib.request
import zipfile
import time

# REECH CENTER DB - CRYPTO AGGTRADES DOWNLOADER
# TARGET: BTCUSDT, ETHUSDT, PEPEUSDT
# SOURCE: Binance Vision Data

DATA_DIR = "/mnt/e/ReechCenter_DB/data/crypto_aggtrades"
os.makedirs(DATA_DIR, exist_ok=True)

SYMBOLS = ["BTCUSDT", "ETHUSDT", "PEPEUSDT"]
YEAR = "2024"
MONTHS = ["01", "02", "03"] # Sample for initial backtest, expand as needed

def download_data():
    for symbol in SYMBOLS:
        for month in MONTHS:
            filename = f"{symbol}-aggTrades-{YEAR}-{month}.zip"
            url = f"https://data.binance.vision/data/spot/monthly/aggTrades/{symbol}/{filename}"
            save_path = os.path.join(DATA_DIR, filename)
            
            if not os.path.exists(save_path):
                print(f"[FETCH] Downloading {symbol} for {YEAR}-{month}...")
                try:
                    urllib.request.urlretrieve(url, save_path)
                    print(f"[SUCCESS] Saved to {save_path}")
                    
                    # Unzip
                    with zipfile.ZipFile(save_path, 'r') as zip_ref:
                        zip_ref.extractall(DATA_DIR)
                    print(f"[UNZIPPED] {filename}")
                    
                except Exception as e:
                    print(f"[ERROR] Failed to download {url}: {e}")
            else:
                print(f"[SKIP] {filename} already exists.")
            time.sleep(1) # Rate limit protection

if __name__ == "__main__":
    print("STARTING REECH CENTER CRYPTO DATA ACQUISITION...")
    download_data()
    print("ACQUISITION COMPLETE.")
