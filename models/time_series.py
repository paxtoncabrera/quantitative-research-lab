import numpy as np
import pandas as pd
from scipy.stats import linregress


def clean(frame):
    if list(frame.columns) != ["date", "value"]:
        raise ValueError("Expected columns date,value")
    df = frame.copy()
    df["date"] = pd.to_datetime(df.date, format="%Y-%m-%d", errors="raise")
    df["value"] = pd.to_numeric(df.value, errors="raise")
    if len(df) < 3 or df.date.isna().any() or df.date.duplicated().any():
        raise ValueError("Provide at least three distinct, valid dates without duplicates")
    if not np.isfinite(df.value).all():
        raise ValueError("Missing or infinite observations")
    df = df.sort_values("date").reset_index(drop=True)
    df["change"] = df.value.diff()
    df["mean_3"] = df.value.rolling(3).mean()
    return df


def summarize(df):
    days = (df.date - df.date.iloc[0]).dt.days
    y = df.value.to_numpy(dtype=float)
    return dict(count=len(y), start=str(df.date.iloc[0].date()),
                end=str(df.date.iloc[-1].date()), mean=float(np.mean(y)),
                median=float(np.median(y)), sample_sd=float(np.std(y, ddof=1)),
                slope_per_day=float(linregress(days, y).slope))
