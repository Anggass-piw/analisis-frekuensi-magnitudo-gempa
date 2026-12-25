"""Plot frekuensi-magnitudo dan peluruhan Omori."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from gutenberg_richter import aki_utsu_b
from omori_decay import main_aftershocks, fit_omori, omori_rate

ROOT = Path(__file__).resolve().parents[1]


def plot_all(out=ROOT / "gr_omori.png"):
    df = pd.read_csv(ROOT / "data/bmkg_earthquakes.csv", parse_dates=["datetime"])
    params = aki_utsu_b(df["magnitude"], mc=3.0)
    mags = np.sort(df.loc[df["magnitude"] >= 3.0, "magnitude"].to_numpy())
    mc = 3.0
    m_grid = np.linspace(mc, mags.max(), 50)
    n_cum = [(mags >= m).sum() for m in m_grid]
    fit = 10 ** (params["a"] - params["b"] * m_grid)

    main_day, times = main_aftershocks(df)
    om = fit_omori(times)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    axes[0].semilogy(m_grid, n_cum, "o", ms=4, label="data kumulatif")
    axes[0].semilogy(m_grid, fit, "-", label=f"fit b={params['b']:.2f}, a={params['a']:.2f}")
    axes[0].set_xlabel("Magnitudo"); axes[0].set_ylabel("N(>=M)"); axes[0].legend(); axes[0].set_title("Hukum Gutenberg-Richter")
    edges = np.arange(0, 91, 2)
    counts, _ = np.histogram(times, bins=edges)
    centers = (edges[:-1] + edges[1:]) / 2
    axes[1].bar(centers, counts / np.diff(edges), width=1.8, alpha=0.5, label="laju susulan")
    tt = np.linspace(0, 90, 300)
    axes[1].plot(tt, omori_rate(tt, om["K"], om["c"], om["p"]), "r-", label=f"Omori p={om['p']:.2f}, c={om['c']:.2f}")
    axes[1].set_xlabel("Hari sejak gempa utama"); axes[1].set_ylabel("Kejadian/hari"); axes[1].legend(); axes[1].set_title("Peluruhan Omori")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out


if __name__ == "__main__":
    print("grafik:", plot_all())
