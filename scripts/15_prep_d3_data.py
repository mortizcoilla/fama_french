#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Export aggregated data as JSON for D3 visualizations in the social
working paper.

Outputs to `working/data/d3/`:
- hero.json         — Mkt-RF beta by ETF (grouped by jurisdiction)
- h1_betas.json     — All 3 betas (Mkt-RF, SMB, HML) with t-stats
- h2_alphas.json    — Alpha FF5F by ETF with significance
- h3_tmom.json      — t-stat UMD for LATAM ETFs
- universe.json     — Sharpe vs vol for all 19 ETFs
- equity_curves.json — Cumulative returns for selected ETFs
- currency.json    — ECH-USD vs IT NOW IPSA-CLP vs USD-equivalent
- factors.json      — Cumulative returns of Kenneth French factors
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

WS = Path(r"C:\\Workspace\Fama-French\working")
PROC = WS / "data" / "processed"
OUT = WS / "data" / "d3"
OUT.mkdir(parents=True, exist_ok=True)


def _is_bcs(label: str) -> bool:
    return label.startswith("BCS-")


def _is_nyse_lse(label: str) -> bool:
    return label.startswith(("NYSE-", "LSE-"))


def _jurisdiction(label: str) -> str:
    if _is_bcs(label):
        return "BCS"
    if _is_nyse_lse(label):
        return "NYSE/LSE"
    return "Other"


def export_hero(regr: pd.DataFrame) -> None:
    """Mkt-RF beta by ETF (FF3F), grouped by jurisdiction."""
    ff3f = regr[regr.model == "FF3F"][["etf", "beta_Mkt-RF", "alpha_pct_m", "R2"]].copy()
    ff3f["jurisdiction"] = ff3f["etf"].map(_jurisdiction)
    ff3f = ff3f.sort_values(["jurisdiction", "beta_Mkt-RF"], ascending=[True, False])
    out = ff3f.rename(columns={"beta_Mkt-RF": "beta", "alpha_pct_m": "alpha", "R2": "r2"})
    out["alpha"] = out["alpha"].round(3)
    out["beta"] = out["beta"].round(3)
    out["r2"] = out["r2"].round(3)
    (OUT / "hero.json").write_text(out.to_json(orient="records", force_ascii=False), encoding="utf-8")


def export_h1_betas(regr: pd.DataFrame) -> None:
    """All 3 betas (Mkt-RF, SMB, HML) per ETF (FF3F) with t-stats."""
    ff3f = regr[regr.model == "FF3F"].copy()
    ff3f["jurisdiction"] = ff3f["etf"].map(_jurisdiction)
    cols = ["etf", "jurisdiction",
            "beta_Mkt-RF", "t_Mkt-RF", "p_Mkt-RF",
            "beta_SMB", "t_SMB", "p_SMB",
            "beta_HML", "t_HML", "p_HML",
            "alpha_pct_m", "alpha_t", "R2"]
    avail = [c for c in cols if c in ff3f.columns]
    out = ff3f[avail].copy()
    for c in out.select_dtypes("float").columns:
        out[c] = out[c].round(4)
    (OUT / "h1_betas.json").write_text(out.to_json(orient="records", force_ascii=False), encoding="utf-8")


def export_h2_alphas(regr: pd.DataFrame) -> None:
    """Alpha FF5F per ETF with significance."""
    ff5f = regr[regr.model == "FF5F"][["etf", "alpha_pct_m", "alpha_t", "alpha_p",
                                       "R2", "n_obs"]].copy()
    ff5f["jurisdiction"] = ff5f["etf"].map(_jurisdiction)
    ff5f["alpha_pct_y"] = (ff5f["alpha_pct_m"] * 12).round(3)
    ff5f["alpha_pct_m"] = ff5f["alpha_pct_m"].round(4)
    ff5f["alpha_t"] = ff5f["alpha_t"].round(3)
    ff5f["alpha_p"] = ff5f["alpha_p"].round(4)
    ff5f["R2"] = ff5f["R2"].round(3)
    (OUT / "h2_alphas.json").write_text(ff5f.to_json(orient="records", force_ascii=False), encoding="utf-8")


def export_h3_tmom(regr: pd.DataFrame) -> None:
    """t-stat UMD for LATAM ETFs (Carhart 4F)."""
    carhart = regr[regr.model == "Carhart4F"][["etf", "beta_Mom", "t_Mom", "p_Mom"]].copy()
    latam = carhart[carhart["etf"].str.startswith(("NYSE-01", "NYSE-02", "NYSE-03", "NYSE-04",
                                                    "NYSE-05", "LSE-11", "BCS-12", "BCS-01",
                                                    "BCS-03"))].copy()
    latam["jurisdiction"] = latam["etf"].map(_jurisdiction)
    latam = latam.sort_values("t_Mom")
    for c in latam.select_dtypes("float").columns:
        latam[c] = latam[c].round(3)
    (OUT / "h3_tmom.json").write_text(latam.to_json(orient="records", force_ascii=False), encoding="utf-8")


def export_universe(metrics: pd.DataFrame) -> None:
    """Sharpe vs vol for all 19 ETFs."""
    df = metrics[["etf", "sharpe", "vol_annual_pct", "mean_annual_pct",
                  "jensen_alpha_annual_pct", "max_drawdown_pct"]].copy()
    df["jurisdiction"] = df["etf"].map(_jurisdiction)
    for c in df.select_dtypes("float").columns:
        df[c] = df[c].round(3)
    (OUT / "universe.json").write_text(df.to_json(orient="records", force_ascii=False), encoding="utf-8")


def export_equity_curves(returns_wide: pd.DataFrame) -> None:
    """Cumulative returns for selected representative ETFs (BCS + NYSE/LSE)."""
    # Pick 4 NYSE/LSE and 3 BCS that have reasonable coverage
    pick = [
        "NYSE-01 ECH (USD)", "NYSE-02 ILF", "NYSE-09 FRDM", "NYSE-05 ARGT",
        "BCS-01 IT NOW S&P IPSA", "BCS-10 Singular NASDAQ 100",
        "BCS-08 Singular Global Equities",
    ]
    avail = [c for c in pick if c in returns_wide.columns]
    sub = returns_wide[avail].copy()
    sub.index = sub.index.strftime("%Y-%m")
    # cumulative returns (1+r).cumprod()
    cum = (1 + sub.fillna(0)).cumprod()
    cum_dict = {"dates": cum.index.tolist(), "series": {}}
    for c in avail:
        cum_dict["series"][c] = cum[c].round(4).tolist()
    (OUT / "equity_curves.json").write_text(json.dumps(cum_dict, ensure_ascii=False), encoding="utf-8")


def export_currency(ech_adj: pd.DataFrame, usdclp_levels: pd.DataFrame) -> None:
    """ECH-USD vs IT NOW IPSA-CLP vs USD-equivalent cumulative returns."""
    date_col = "date" if "date" in ech_adj.columns else "Date"
    if date_col in ech_adj.columns:
        ech_adj = ech_adj.set_index(date_col)
    date_col_u = "date" if "date" in usdclp_levels.columns else "Date"
    if date_col_u in usdclp_levels.columns:
        usdclp_levels = usdclp_levels.set_index(date_col_u)
    usdclp_levels.index = pd.to_datetime(usdclp_levels.index).to_period("M").to_timestamp("M")
    ech_adj.index = pd.to_datetime(ech_adj.index).to_period("M").to_timestamp("M")

    series = {}
    if "ipsa_clp_pct" in ech_adj.columns:
        series["IT NOW IPSA (CLP)"] = (1 + ech_adj["ipsa_clp_pct"].fillna(0) / 100).cumprod()
    if "ipsa_usd_pct" in ech_adj.columns:
        series["IT NOW IPSA (USD-equiv)"] = (1 + ech_adj["ipsa_usd_pct"].fillna(0) / 100).cumprod()
    if "ech_usd_pct" in ech_adj.columns:
        series["ECH-USD"] = (1 + ech_adj["ech_usd_pct"].fillna(0) / 100).cumprod()

    # align to common dates
    if series:
        common = sorted(set.intersection(*[set(s.index) for s in series.values()]))
        common_str = [pd.Timestamp(d).strftime("%Y-%m") for d in common]
        out = {"dates": common_str, "series": {}}
        for k, s in series.items():
            out["series"][k] = [float(round(s.loc[d], 4)) if pd.notna(s.loc[d]) else None
                                for d in common]
        (OUT / "currency.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")


def export_factors(em_factors: pd.DataFrame) -> None:
    """Cumulative returns of Kenneth French factors."""
    if "Date" in em_factors.columns:
        em_factors = em_factors.set_index("Date")
    em_factors.index = pd.to_datetime(em_factors.index).to_period("M").to_timestamp("M")
    out = {"dates": em_factors.index.strftime("%Y-%m").tolist()}
    for f in ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "Mom"]:
        if f in em_factors.columns:
            cum = (1 + em_factors[f].fillna(0) / 100).cumprod()
            out[f] = [float(round(v, 4)) if pd.notna(v) else None for v in cum]
    (OUT / "factors.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    print("Loading CSVs...")
    regr = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
    metrics = pd.read_csv(PROC / "metrics" / "etf_metrics.csv")
    returns_wide = pd.read_csv(PROC / "etf_returns_wide.csv", index_col=0, parse_dates=True)
    em_factors = pd.read_csv(PROC / "em_factors.csv", parse_dates=["Date"])
    ech_adj = pd.read_csv(PROC / "ech_currency_adjusted.csv", parse_dates=["date"])
    usdclp = pd.read_csv(PROC / "usdclp_levels.csv", parse_dates=["date"])

    print("Exporting hero (Mkt-RF beta by ETF)...")
    export_hero(regr)
    print("Exporting h1_betas (Mkt-RF, SMB, HML per ETF)...")
    export_h1_betas(regr)
    print("Exporting h2_alphas (FF5F alpha per ETF)...")
    export_h2_alphas(regr)
    print("Exporting h3_tmom (LATAM momentum)...")
    export_h3_tmom(regr)
    print("Exporting universe (Sharpe vs vol)...")
    export_universe(metrics)
    print("Exporting equity_curves...")
    export_equity_curves(returns_wide)
    print("Exporting currency (USD/CLP robustness)...")
    export_currency(ech_adj, usdclp)
    print("Exporting factors (cumulative)...")
    export_factors(em_factors)

    print(f"Done. {len(list(OUT.glob('*.json')))} JSON files in {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
