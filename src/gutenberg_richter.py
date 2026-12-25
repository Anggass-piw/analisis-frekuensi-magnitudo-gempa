"""Estimasi parameter Gutenberg-Richter (a dan b-value) dengan metode MLE Aki-Utsu."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def aki_utsu_b(magnitudes, mc=3.0, bin_width=0.1):
    m = np.asarray(magnitudes, dtype=float)
    m = m[m >= mc]
    n = len(m)
    if n < 10:
        raise ValueError("data terlalu sedikit di atas magnitude kelengkapan")
    mean_m = m.mean()
    b = np.log10(np.e) / (mean_m - (mc - bin_width / 2))
    a = np.log10(n) + b * mc  # a untuk jumlah kumulatif per periode observasi
    return {"a": float(a), "b": float(b), "n": int(n), "mc": float(mc)}


def annual_rate(magnitudes, years_span, mc=3.0):
    m = np.asarray(magnitudes)
    return float((m >= mc).sum() / years_span)


if __name__ == "__main__":
    df = pd.read_csv(ROOT / "data/bmkg_earthquakes.csv", parse_dates=["datetime"])
    span = (df["datetime"].max() - df["datetime"].min()).days / 365.25
    res = aki_utsu_b(df["magnitude"], mc=3.0)
    print("Gutenberg-Richter:", {k: round(v, 4) if isinstance(v, float) else v for k, v in res.items()})
    print("laju gempa M>=3 per tahun:", round(annual_rate(df["magnitude"], span), 1))
