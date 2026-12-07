import pandas as pd

from strategy.indicators import add_indicators
from strategy.signals import generate_signal
from backtest.engine import run_backtest


FILE = "data/historical/RELIANCE_NS.csv"


# Load data
df = pd.read_csv(
    FILE,
    header=[0, 1],
    index_col=0
)

# Normalize yfinance columns
df.columns = df.columns.get_level_values(0)
df.index = pd.to_datetime(df.index)

# Indicators
df = add_indicators(df)

# Signals
df = generate_signal(df)

# Remove rows where indicators aren't ready
df = df.dropna()

# Run backtest
final_capital, trades = run_backtest(df)


print("\n" + "=" * 50)
print("BACKTEST RESULT")
print("=" * 50)

print(f"Starting capital : ₹5000.00")
print(f"Final capital    : ₹{final_capital:.2f}")

profit = final_capital - 5000

print(f"Net P&L          : ₹{profit:.2f}")
print(f"Return           : {(profit / 5000) * 100:.2f}%")

print(f"Total trades     : {len(trades)}")

if len(trades) > 0:

    winning = trades[trades["pnl"] > 0]
    losing = trades[trades["pnl"] < 0]

    print(f"Winning trades   : {len(winning)}")
    print(f"Losing trades    : {len(losing)}")

    win_rate = len(winning) / len(trades) * 100

    print(f"Win rate         : {win_rate:.2f}%")

    print("\nTrade history:")
    print(trades.to_string(index=False))

else:
    print("No trades generated.")
