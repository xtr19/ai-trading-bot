import pandas as pd


INITIAL_CAPITAL = 5000.0
ATR_MULTIPLIER = 1.5


def run_backtest(df: pd.DataFrame):

    capital = INITIAL_CAPITAL
    position = 0
    entry_price = 0.0
    stop_loss = 0.0
    entry_date = None

    trades = []

    for i in range(1, len(df)):

        row = df.iloc[i]
        previous = df.iloc[i - 1]

        close = float(row["Close"])
        high = float(row["High"])
        low = float(row["Low"])

        signal = previous["Signal"]
        atr = float(previous["ATR_14"])

        # -------------------------------------------------
        # ENTER
        # -------------------------------------------------
        if position == 0 and signal == "BUY":

            entry_price = close

            if atr <= 0:
                continue

            stop_loss = entry_price - (
                ATR_MULTIPLIER * atr
            )

            # Maximum shares affordable
            position = int(capital // entry_price)

            if position <= 0:
                continue

            entry_date = df.index[i]

            capital -= position * entry_price

            print(
                f"BUY  {entry_date.date()} | "
                f"Price: ₹{entry_price:.2f} | "
                f"Qty: {position} | "
                f"SL: ₹{stop_loss:.2f}"
            )

        # -------------------------------------------------
        # MANAGE OPEN POSITION
        # -------------------------------------------------
        elif position > 0:

            exit_reason = None
            exit_price = None

            # Stop loss
            if low <= stop_loss:
                exit_price = stop_loss
                exit_reason = "STOP_LOSS"

            # Trend/momentum exit
            elif signal == "EXIT":
                exit_price = close
                exit_reason = "SIGNAL_EXIT"

            if exit_price is not None:

                pnl = (
                    exit_price - entry_price
                ) * position

                capital += position * exit_price

                trades.append({
                    "entry_date": entry_date,
                    "exit_date": df.index[i],
                    "entry_price": entry_price,
                    "exit_price": exit_price,
                    "quantity": position,
                    "pnl": pnl,
                    "reason": exit_reason,
                })

                print(
                    f"SELL {df.index[i].date()} | "
                    f"Price: ₹{exit_price:.2f} | "
                    f"P&L: ₹{pnl:.2f} | "
                    f"Reason: {exit_reason}"
                )

                position = 0
                entry_price = 0.0
                stop_loss = 0.0
                entry_date = None

    # Close any remaining position at final close
    if position > 0:

        final_price = float(df.iloc[-1]["Close"])

        pnl = (
            final_price - entry_price
        ) * position

        capital += position * final_price

        trades.append({
            "entry_date": entry_date,
            "exit_date": df.index[-1],
            "entry_price": entry_price,
            "exit_price": final_price,
            "quantity": position,
            "pnl": pnl,
            "reason": "END_OF_DATA",
        })

    trades_df = pd.DataFrame(trades)

    return capital, trades_df
