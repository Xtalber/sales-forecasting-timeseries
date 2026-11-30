"""Lag and rolling feature engineering for time-series forecasting."""
import pandas as pd
from sklearn.preprocessing import StandardScaler


def prepare_data(df: pd.DataFrame, target_col: str, test_size: float = 0.2, random_state: int = 42):
    work = df[["Date", target_col]].copy().sort_values("Date").reset_index(drop=True)
    for lag in [1, 2, 3, 5]:
        work[f"lag_{lag}"] = work[target_col].shift(lag)
    work["rolling_mean_3"] = work[target_col].shift(1).rolling(3).mean()
    work["rolling_std_3"] = work[target_col].shift(1).rolling(3).std().fillna(0.0)
    work = work.dropna().reset_index(drop=True)

    feature_cols = [c for c in work.columns if c not in {"Date", target_col}]
    split_idx = max(1, int(len(work) * (1 - test_size)))
    X_train = work[feature_cols].iloc[:split_idx]
    X_test = work[feature_cols].iloc[split_idx:]
    y_train = work[target_col].iloc[:split_idx]
    y_test = work[target_col].iloc[split_idx:]
    return X_train, X_test, y_train, y_test, StandardScaler()
