import pandas as pd

from strategy.indicators import add_indicators
from strategy.signals import generate_signal


FILE = "data/historical/RELIANCE_NS.csv"

df = pd.read_csv(FILE, header=[0, 1], index_col=0)

df.columns = df.columns.get_level_values(0)
df.index = pd.to_datetime(df.index)

df = add_indicators(df)
df = generate_signal(df)

print("\nLatest signals:\n")

print(
    df[
        [
            "Close",
            "EMA_9",
            "EMA_21",
            "RSI_14",
            "MACD",
            "MACD_SIGNAL",
            "Signal",
        ]
    ].tail(20)
)

print("\nSignal counts:")
print(df["Signal"].value_counts())
