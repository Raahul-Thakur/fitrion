# tracker/charts.py

import matplotlib.pyplot as plt
import pandas as pd


def weight_trend_chart(df: pd.DataFrame):
    if df.empty or "weight_kg" not in df.columns:
        return None

    df = df.dropna(subset=["weight_kg"])
    if df.empty:
        return None

    fig, ax = plt.subplots()
    ax.plot(df["date"], df["weight_kg"], marker="o")
    ax.set_xlabel("Date")
    ax.set_ylabel("Weight (kg)")
    ax.set_title("Weight Trend")
    fig.autofmt_xdate()
    return fig
