
import pandas as pd


# Read both CSV files
nifty50 = pd.read_csv("data/nifty50.csv", dtype=str)

dhan_instruments = pd.read_csv(
    "data/dhan_instruments.csv",
    dtype=str,
    low_memory=False
)


# Filter Dhan instruments:
# NSE = National Stock Exchange
# E   = Equity segment
# EQ  = Ordinary equity shares

dhan_stocks = dhan_instruments[
    (dhan_instruments["SEM_EXM_EXCH_ID"] == "NSE")
    & (dhan_instruments["SEM_SEGMENT"] == "E")
    & (dhan_instruments["SEM_SERIES"] == "EQ")
].copy()


# Clean symbols before matching
nifty50["Symbol"] = nifty50["Symbol"].str.strip().str.upper()

dhan_stocks["SEM_TRADING_SYMBOL"] = (
    dhan_stocks["SEM_TRADING_SYMBOL"].str.strip().str.upper()
)


# Check for duplicate symbols in Dhan's filtered list
duplicates = dhan_stocks[
    dhan_stocks["SEM_TRADING_SYMBOL"].duplicated(keep=False)
]

if not duplicates.empty:
    print("Duplicate symbols found in Dhan instruments:")
    print(duplicates["SEM_TRADING_SYMBOL"].to_string(index=False))
    raise ValueError("Cannot safely match duplicate Dhan symbols.")


# Match Nifty 50 symbols with Dhan instruments
matched_stocks = nifty50.merge(
    dhan_stocks,
    left_on="Symbol",
    right_on="SEM_TRADING_SYMBOL",
    how="left",
    validate="one_to_one"
)


# Find stocks that could not be matched
unmatched = matched_stocks[
    matched_stocks["SEM_SMST_SECURITY_ID"].isna()
]


print("Nifty 50 stocks:", len(nifty50))
print("Matched stocks:", len(matched_stocks) - len(unmatched))
print("Unmatched stocks:", len(unmatched))


if not unmatched.empty:
    print("\nUnmatched symbols:")
    print(unmatched["Symbol"].to_string(index=False))
    raise ValueError("Some Nifty 50 stocks could not be matched.")


# Keep only the columns we need
stock_list = matched_stocks[
    [
        "Company Name",
        "Symbol",
        "SEM_SMST_SECURITY_ID",
        "SEM_EXM_EXCH_ID",
        "SEM_SEGMENT"
    ]
].copy()


# Rename columns for easier use in Python
stock_list.columns = [
    "company_name",
    "symbol",
    "security_id",
    "exchange",
    "segment"
]


# Save the final stock list
stock_list.to_csv("data/nifty50_dhan.csv", index=False)

print("\nSuccessfully created data/nifty50_dhan.csv")
print(stock_list.to_string(index=False))
