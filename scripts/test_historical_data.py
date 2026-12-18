
import sys
from pathlib import Path
from datetime import date, timedelta

import pandas as pd


# Find the main project directory (GapBot)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Add the project directory to Python's import path.
# This allows us to import dhan.py from the parent directory.
sys.path.insert(0, str(PROJECT_ROOT))

from dhan import get_historical_data


# Load our matched Nifty 50 stock list
stock_list = pd.read_csv(
    PROJECT_ROOT / "data" / "nifty50_dhan.csv",
    dtype=str
)


# Select the first stock (ADANIENT) for testing
stock = stock_list.iloc[0]

security_id = stock["security_id"]
symbol = stock["symbol"]


# Request the last 10 calendar days of historical data.
# Dhan's toDate is exclusive, so we use tomorrow's date.
from_date = (date.today() - timedelta(days=10)).isoformat()
to_date = (date.today() + timedelta(days=1)).isoformat()


print(f"Fetching historical data for {symbol}...")
print(f"Date range: {from_date} to {to_date}")


# Fetch historical candle data from Dhan
data = get_historical_data(
    security_id=security_id,
    from_date=from_date,
    to_date=to_date,
)


# Check whether Dhan returned any candle data
if not data.get("close"):
    print("No historical candle data received.")
    print("API response:", data)
    raise SystemExit(1)


# Display the latest five available candles
total_candles = len(data["close"])
start_index = max(0, total_candles - 5)

print(f"\nTotal candles received: {total_candles}")
print("\nLATEST CANDLES")

for i in range(start_index, total_candles):
    print(f"\nCandle {i + 1}")
    print("Open:", data["open"][i])
    print("High:", data["high"][i])
    print("Low:", data["low"][i])
    print("Close:", data["close"][i])
    print("Volume:", data["volume"][i])
    print("Timestamp:", data["timestamp"][i])
