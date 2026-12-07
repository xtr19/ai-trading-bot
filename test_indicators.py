import pandas as pd

from strategy.indicators import add_indicators


FILE = "data/historical/RELIANCE_NS.csv"

df = pd.read_csv(FILE, header=[0, 1], index_col=0)

# Convert the yfinance multi-level columns
df.columns = df.columns.get_level_values(0)

df.index = pd.to_datetime(df.index)

df = add_indicators(df)

print("\nLatest market data + indicators:\n")
print(
    df[
        [
            "Close",
            "EMA_9",
            "EMA_21",
            "RSI_14",
            "MACD",
            "MACD_SIGNAL",
            "ATR_14",
            "VOLUME_SMA_20",
        ]
    ].tail(10)
)
