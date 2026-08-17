#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate key figures for cap 4 and cap 6."""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # no display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore", category=FutureWarning)

PROC = Path(r"C:\\Workspace\\Fama-French\working\data\processed")
FIG_DIR = Path(r"C:\\Workspace\\Fama-French\working\figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Style
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "figure.dpi": 110,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
})

# Color palette
BCS = "#1f77b4"
NYSE_LSE = "#d62728"
EM = "#2ca02c"


def fig4_1_cumret() -> Path:
    """Figure 4.1 — Cumulative returns BCS vs NYSE/LSE Chile-pesado (ECH-CLP vs ECH-USD)."""
    etf = pd.read_csv(PROC / "etf_returns_wide.csv", index_col=0, parse_dates=True)
    etf.index = etf.index.to_period("M").to_timestamp("M")
    fig, ax = plt.subplots(figsize=(8, 5))
    pairs = [
        ("NYSE-01 ECH (USD)",  "ECH-USD (NYSE Arca)"),
        ("BCS-12 ECH BCS (CLP)", "ECH-CLP (BCS)"),
    ]
    for ticker, label in pairs:
        if ticker in etf.columns:
            cum = (1 + etf[ticker].dropna()).cumprod() - 1
            ax.plot(cum.index, cum.values * 100, label=label, linewidth=1.6)
    ax.set_title("Retorno acumulado — ECH Chile ETF en dos jurisdicciones")
    ax.set_ylabel("Retorno acumulado (%)")
    ax.set_xlabel("Mes")
    ax.axhline(0, color="gray", linewidth=0.5, linestyle="--")
    ax.legend(loc="lower left")
    ax.grid(alpha=0.3)
    out = FIG_DIR / "fig_4_1_cumret_ech_clp_vs_usd.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig4_2_coverage() -> Path:
    """Figure 4.2 — Coverage heatmap of 19 ETF by year."""
    etf = pd.read_csv(PROC / "etf_returns_wide.csv", index_col=0, parse_dates=True)
    etf.index = etf.index.to_period("M").to_timestamp("M")
    cov = (~etf.isna()).astype(int)
    cov["year"] = cov.index.year
    yearly = cov.groupby("year").sum()  # number of ETFs with data per year

    fig, ax = plt.subplots(figsize=(9, 5))
    im = ax.imshow(yearly.T.values, aspect="auto", cmap="YlGnBu",
                   extent=[yearly.index.min(), yearly.index.max() + 1, 0, len(etf.columns)])
    ax.set_yticks(np.arange(len(etf.columns)) + 0.5)
    ax.set_yticklabels(etf.columns, fontsize=8)
    ax.set_xlabel("Año")
    ax.set_title("Cobertura mensual por ETF y año (199 cells = observación válida)")
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("# ETF con datos en el mes")
    out = FIG_DIR / "fig_4_2_coverage_heatmap.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig4_3_em_factors() -> Path:
    """Figure 4.3 — EM 5 Factors + Mom: cumulative returns."""
    em = pd.read_csv(PROC / "em_factors.csv", index_col=0, parse_dates=True)
    em.index = em.index.to_period("M").to_timestamp("M")
    factors = ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "Mom"]
    avail = [c for c in factors if c in em.columns]
    fig, ax = plt.subplots(figsize=(8, 5))
    for f in avail:
        cum = (1 + em[f].dropna() / 100.0).cumprod() - 1
        ax.plot(cum.index, cum.values * 100, label=f, linewidth=1.4)
    ax.set_title("Retorno acumulado — Kenneth French EM 5 Factors + Mom (1989-2026)")
    ax.set_ylabel("Retorno acumulado (%)")
    ax.set_xlabel("Mes")
    ax.axhline(0, color="gray", linewidth=0.5, linestyle="--")
    ax.legend(loc="upper left", ncol=3, fontsize=9)
    ax.grid(alpha=0.3)
    out = FIG_DIR / "fig_4_3_em_factors_cumret.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig6_1_betas_h1() -> Path:
    """Figure 6.1 — H1: boxplot of FF3F betas (Mkt-RF, SMB, HML) by group."""
    regr = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
    ff3f = regr[regr.model == "FF3F"].copy()
    ff3f["group"] = ff3f.etf.apply(lambda x: "BCS" if x.startswith("BCS-") else "NYSE/LSE")
    fig, axes = plt.subplots(1, 3, figsize=(11, 4), sharey=False)
    for i, factor in enumerate(["Mkt-RF", "SMB", "HML"]):
        ax = axes[i]
        bcs_v = ff3f[ff3f.group == "BCS"][f"beta_{factor}"].dropna()
        nys_v = ff3f[ff3f.group == "NYSE/LSE"][f"beta_{factor}"].dropna()
        ax.boxplot([bcs_v, nys_v], tick_labels=["BCS", "NYSE/LSE"], patch_artist=True,
                   boxprops=dict(facecolor="#f0f0f0"))
        for j, vals in enumerate([bcs_v, nys_v]):
            x = np.random.normal(j + 1, 0.05, size=len(vals))
            ax.scatter(x, vals, alpha=0.6, color=[BCS, NYSE_LSE][j], s=30, zorder=3)
        ax.set_title(f"β({factor}) — FF3F")
        ax.set_ylabel(f"β({factor})")
        ax.axhline(0, color="gray", linewidth=0.5, linestyle="--")
        ax.grid(alpha=0.3, axis="y")
    fig.suptitle("H1 — Distribución de betas FF3F por grupo (BCS vs NYSE/LSE)", y=1.02)
    out = FIG_DIR / "fig_6_1_betas_h1.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig6_2_alpha_h2() -> Path:
    """Figure 6.2 — H2: FF5F alphas (annualized) by group."""
    regr = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
    ff5f = regr[regr.model == "FF5F"].copy()
    ff5f["group"] = ff5f.etf.apply(lambda x: "BCS" if x.startswith("BCS-") else "NYSE/LSE")
    ff5f["alpha_annual_pct"] = ff5f["alpha_pct_m"] * 12
    fig, ax = plt.subplots(figsize=(8, 5))
    bcs_a = ff5f[ff5f.group == "BCS"]["alpha_annual_pct"].dropna()
    nys_a = ff5f[ff5f.group == "NYSE/LSE"]["alpha_annual_pct"].dropna()
    ax.boxplot([bcs_a, nys_a], tick_labels=["BCS", "NYSE/LSE"], patch_artist=True,
               boxprops=dict(facecolor="#f0f0f0"))
    for j, vals in enumerate([bcs_a, nys_a]):
        x = np.random.normal(j + 1, 0.05, size=len(vals))
        ax.scatter(x, vals, alpha=0.6, color=[BCS, NYSE_LSE][j], s=40, zorder=3)
    ax.axhline(0, color="gray", linewidth=0.5, linestyle="--")
    ax.set_title("H2 — α de Jensen (FF5F, anualizado) por grupo")
    ax.set_ylabel("α anualizado (%)")
    ax.grid(alpha=0.3, axis="y")
    out = FIG_DIR / "fig_6_2_alpha_h2.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig6_3_tmom_h3() -> Path:
    """Figure 6.3 — H3: distribution of t-stat of beta_Mom (Carhart 4F) for LATAM ETF."""
    regr = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
    carhart = regr[regr.model == "Carhart4F"].copy()
    latam = [
        "NYSE-01 ECH (USD)", "NYSE-02 ILF", "NYSE-03 EWZ", "NYSE-04 EWW",
        "NYSE-05 ARGT", "LSE-11 LTAM", "BCS-12 ECH BCS (CLP)",
        "BCS-01 IT NOW S&P IPSA", "BCS-03 IT NOW Chile Dividend",
    ]
    latam_t = carhart[carhart.etf.isin(latam)]["t_Mom"].dropna()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(latam_t, bins=8, color="#2ca02c", edgecolor="white", alpha=0.8)
    ax.axvline(0, color="red", linewidth=1.2, linestyle="--", label="H0: media=0")
    ax.axvline(latam_t.mean(), color="black", linewidth=1.0, linestyle="-",
               label=f"media={latam_t.mean():.2f}")
    ax.set_title("H3 — Distribución de t-estadísticos de β(Mom) en Carhart 4F (ETF LATAM)")
    ax.set_xlabel("t-estadístico de β(Mom)")
    ax.set_ylabel("# ETF")
    ax.legend()
    ax.grid(alpha=0.3, axis="y")
    out = FIG_DIR / "fig_6_3_tmom_h3.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig6_4_sharpe_bar() -> Path:
    """Figure 6.4 — Sharpe ratio bar chart for all 19 ETF, sorted."""
    metrics = pd.read_csv(PROC / "metrics" / "etf_metrics.csv")
    metrics = metrics.sort_values("sharpe", ascending=True)
    colors = [BCS if e.startswith("BCS-") else NYSE_LSE for e in metrics.etf]
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.barh(metrics.etf, metrics.sharpe, color=colors, edgecolor="white")
    ax.axvline(0, color="gray", linewidth=0.5, linestyle="--")
    ax.set_title("Sharpe ratio anualizado — 19 ETF (BCS en azul, NYSE/LSE en rojo)")
    ax.set_xlabel("Sharpe")
    ax.grid(alpha=0.3, axis="x")
    out = FIG_DIR / "fig_6_4_sharpe_bar.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig6_5_alphas_panel() -> Path:
    """Figure 6.5 — Panel: alpha and t-stat across 4 models for 5 representative ETF."""
    regr = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
    selected = ["NYSE-01 ECH (USD)", "BCS-12 ECH BCS (CLP)", "NYSE-02 ILF",
                "BCS-01 IT NOW S&P IPSA", "LSE-11 LTAM"]
    fig, ax = plt.subplots(figsize=(10, 5))
    models = ["CAPM", "FF3F", "Carhart4F", "FF5F"]
    width = 0.16
    x = np.arange(len(selected))
    for i, m in enumerate(models):
        sub = regr[(regr.model == m) & (regr.etf.isin(selected))]
        alphas = [sub[sub.etf == e]["alpha_pct_m"].iloc[0] * 12 if len(sub[sub.etf == e]) else 0
                  for e in selected]
        ax.bar(x + (i - 1.5) * width, alphas, width, label=m, alpha=0.85)
    ax.set_xticks(x)
    ax.set_xticklabels([e.split(" ", 1)[1] if " " in e else e for e in selected],
                       rotation=15, ha="right")
    ax.axhline(0, color="black", linewidth=0.6)
    ax.set_ylabel("α anualizado (% / 12)")
    ax.set_title("Alphas anuales por modelo — 5 ETF representativos")
    ax.legend(title="Modelo", loc="upper left")
    ax.grid(alpha=0.3, axis="y")
    out = FIG_DIR / "fig_6_5_alphas_panel.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def main() -> int:
    out_files = []
    out_files.append(fig4_1_cumret())
    out_files.append(fig4_2_coverage())
    out_files.append(fig4_3_em_factors())
    out_files.append(fig6_1_betas_h1())
    out_files.append(fig6_2_alpha_h2())
    out_files.append(fig6_3_tmom_h3())
    out_files.append(fig6_4_sharpe_bar())
    out_files.append(fig6_5_alphas_panel())
    print(f"Generated {len(out_files)} figures in {FIG_DIR}:")
    for f in out_files:
        print(f"  {f.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
