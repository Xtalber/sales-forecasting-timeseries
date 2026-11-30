"""Exploratory Data Analysis for time-series forecasting."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def run_eda(df: pd.DataFrame, target_col: str, figures_dir: Path) -> dict:
    figures_dir.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(df["Date"], df[target_col], color="#2563eb", linewidth=1.5)
    ax.set_title(f"Time-Series History ({target_col})")
    ax.set_xlabel("Date")
    ax.set_ylabel(target_col)
    fig.tight_layout()
    fig.savefig(figures_dir / "eda_timeseries.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    df[target_col].pct_change().dropna().hist(bins=30, ax=ax, color="#0ea5e9")
    ax.set_title("Period-over-Period Return Distribution")
    fig.tight_layout()
    fig.savefig(figures_dir / "eda_returns_dist.png", dpi=150)
    plt.close(fig)

    return {
        "n_observations": int(len(df)),
        "start_date": str(df["Date"].min().date()),
        "end_date": str(df["Date"].max().date()),
        "mean_value": round(float(df[target_col].mean()), 4),
    }
