import yfinance as yf

TICKER = "RELIANCE.NS"
PERIOD = "2y"
INTERVAL = "1d"

print(f"Downloading {TICKER} data...")

data = yf.download(
    TICKER,
    period=PERIOD,
    interval=INTERVAL,
    auto_adjust=True,
    progress=False,
)

if data.empty:
    raise RuntimeError("No market data was downloaded.")

data.to_csv(f"data/historical/{TICKER.replace('.', '_')}.csv")

print(f"Downloaded {len(data)} rows.")
print(data.tail())
