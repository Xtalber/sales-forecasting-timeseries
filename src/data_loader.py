"""Data loader for Sales Forecasting (Monthly Shampoo Sales Time-Series)."""
from pathlib import Path
import pandas as pd
import requests

URL = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/shampoo.csv"


def load_data(data_dir: Path | None = None) -> tuple[pd.DataFrame, str]:
    base = Path(data_dir) if data_dir else Path("data/raw")
    base.mkdir(parents=True, exist_ok=True)
    csv_path = base / "shampoo_sales.csv"
    if not csv_path.exists():
        resp = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=60)
        resp.raise_for_status()
        csv_path.write_bytes(resp.content)
    df = pd.read_csv(csv_path)
    df.columns = ["Month", "Sales"]
    df["Date"] = pd.date_range(start="2001-01-01", periods=len(df), freq="MS")
    df["Close"] = pd.to_numeric(df["Sales"], errors="coerce")
    return df[["Date", "Close"]].dropna().reset_index(drop=True), "Close"
