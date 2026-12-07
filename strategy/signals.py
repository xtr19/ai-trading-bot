import pandas as pd


def generate_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["Signal"] = "WAIT"

    # Strong bullish trend
    bullish_trend = (
        df["EMA_20"] > df["EMA_50"]
    )

    # Strong enough trend
    strong_trend = (
        df["ADX"] >= 20
    )

    # Healthy bullish momentum
    bullish_momentum = (
        (df["RSI_14"] >= 50)
        & (df["RSI_14"] <= 68)
    )

    # MACD confirmation
    macd_confirmation = (
        df["MACD"] > df["MACD_SIGNAL"]
    )

    # Volume confirmation
    volume_confirmation = (
        df["Volume"] > df["VOLUME_SMA_20"]
    )

    buy_condition = (
        bullish_trend
        & strong_trend
        & bullish_momentum
        & macd_confirmation
        & volume_confirmation
    )

    df.loc[buy_condition, "Signal"] = "BUY"

    # Exit conditions
    bearish_trend = (
        df["EMA_20"] < df["EMA_50"]
    )

    momentum_break = (
        df["RSI_14"] < 45
    )

    macd_break = (
        df["MACD"] < df["MACD_SIGNAL"]
    )

    exit_condition = (
        bearish_trend
        | momentum_break
        | macd_break
    )

    df.loc[exit_condition, "Signal"] = "EXIT"

    return df
