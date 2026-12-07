import pandas as pd
import ta


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # -------------------------
    # Trend
    # -------------------------
    df["EMA_20"] = ta.trend.EMAIndicator(
        close=df["Close"],
        window=20
    ).ema_indicator()

    df["EMA_50"] = ta.trend.EMAIndicator(
        close=df["Close"],
        window=50
    ).ema_indicator()

    # -------------------------
    # Momentum
    # -------------------------
    df["RSI_14"] = ta.momentum.RSIIndicator(
        close=df["Close"],
        window=14
    ).rsi()

    macd = ta.trend.MACD(
        close=df["Close"],
        window_fast=12,
        window_slow=26,
        window_sign=9
    )

    df["MACD"] = macd.macd()
    df["MACD_SIGNAL"] = macd.macd_signal()

    # -------------------------
    # Trend strength
    # -------------------------
    adx = ta.trend.ADXIndicator(
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        window=14
    )

    df["ADX"] = adx.adx()

    # -------------------------
    # Volatility
    # -------------------------
    df["ATR_14"] = ta.volatility.AverageTrueRange(
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        window=14
    ).average_true_range()

    # -------------------------
    # Volume
    # -------------------------
    df["VOLUME_SMA_20"] = (
        df["Volume"].rolling(20).mean()
    )

    return df
