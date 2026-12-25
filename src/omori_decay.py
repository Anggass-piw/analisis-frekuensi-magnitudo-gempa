"""Fit hukum Omori untuk rangkaian gempa susulan: rate(t) = K / (t + c)^p."""
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def omori_rate(t, K, c, p):
    return K / np.power(t + c, p)


def fit_omori(aftershock_times, t_max=90.0):
    """aftershock_times: waktu (hari) sejak gempa utama. Mengembalikan K, c, p."""
    t = np.asarray(aftershock_times, dtype=float)
    edges = [0, 1, 2, 3, 5, 7, 10, 14, 21, 30, 45, 60, 90]
    if t_max > edges[-1]:
        edges.append(float(t_max))
    edges = np.array(edges, dtype=float)
    counts, _ = np.histogram(t, bins=edges)
    dt = np.diff(edges)
    centers = (edges[:-1] + edges[1:]) / 2
    rates = counts / dt
    popt, _ = curve_fit(omori_rate, centers, rates, p0=[10, 0.1, 1.0],
                        bounds=([0, 1e-4, 0.3], [1e4, 10, 2.5]), maxfev=10000)
    return {"K": float(popt[0]), "c": float(popt[1]), "p": float(popt[2])}


def main_aftershocks(df, min_mag=3.0, window_days=90):
    day = df["datetime"].dt.floor("D")
    main_day = day.value_counts().idxmax()
    t0 = df.loc[day == main_day, "datetime"].min()
    sel = df[(df["datetime"] > t0) & (df["datetime"] <= t0 + pd.Timedelta(days=window_days)) & (df["magnitude"] >= min_mag)]
    times = (sel["datetime"] - t0).dt.total_seconds() / 86400.0
    return main_day, times.to_numpy()


if __name__ == "__main__":
    df = pd.read_csv(ROOT / "data/bmkg_earthquakes.csv", parse_dates=["datetime"])
    main_day, times = main_aftershocks(df)
    print("gempa utama:", main_day.date(), "| jumlah gempa susulan:", len(times))
    print("parameter Omori:", {k: round(v, 4) for k, v in fit_omori(times).items()})
