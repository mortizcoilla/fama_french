#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate extra D3 data for v4.4 (empty-section + stat chart fills).

Reads processed CSVs and produces 4 small JSON blobs for the social HTML:
  - metrics_grouped.json  : BCS vs NYSE/LSE mean +/- SE for each of 12 metrics
  - sharpe_by_etf.json    : sorted horizontal bar of Sharpe ratio per ETF
  - smart_beta_mirage.json: scatter of alpha (FF5F) vs tracking error
  - factors_corr.json     : 5x5 Pearson correlation matrix of FF5F factors
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(r"C:\\Workspace\Fama-French\working")
PROC = WS / "data" / "processed"
D3 = WS / "data" / "d3"
D3.mkdir(parents=True, exist_ok=True)


def _jurisdiction(etf: str) -> str:
    e = str(etf).upper()
    if e.startswith("BCS"):
        return "BCS"
    if e.startswith("LSE") or e.startswith("NYSE"):
        return "NYSE/LSE"
    return "OTHER"


def _group_color(j: str) -> str:
    return {"BCS": "#3B878C", "NYSE/LSE": "#081630"}.get(j, "#5C6478")


# ---------------------------------------------------------------------------
# 1) metrics_grouped.json — BCS vs NYSE/LSE mean +/- SE per metric
# ---------------------------------------------------------------------------
def make_metrics_grouped() -> None:
    df = pd.read_csv(PROC / "metrics" / "etf_metrics.csv")
    df["group"] = df["etf"].map(_jurisdiction)
    metrics = [
        ("sharpe", "Sharpe"),
        ("sortino", "Sortino"),
        ("treynor", "Treynor"),
        ("info_ratio", "Info Ratio"),
        ("jensen_alpha_annual_pct", "Jensen α (%, annual)"),
        ("max_drawdown_pct", "Max DD (%, neg)"),
        ("tracking_error_annual_pct", "Tracking Err (%, annual)"),
        ("calmar", "Calmar"),
        ("omega", "Omega"),
        ("m2_annual_pct", "M² (%, annual)"),
        ("mean_annual_pct", "Mean Return (%, annual)"),
        ("vol_annual_pct", "Volatility (%, annual)"),
    ]
    rows: list[dict] = []
    for col, label in metrics:
        if col not in df.columns:
            continue
        entry: dict = {"metric": label, "key": col, "bcs": None, "nyse_lse": None}
        for grp, key in (("BCS", "bcs"), ("NYSE/LSE", "nyse_lse")):
            sub = df[df["group"] == grp][col].dropna()
            if len(sub) >= 1:
                # Use median instead of mean for the 12-metric comparison so a
                # single extreme ETF (e.g. BCS-03 with 1.86 Sharpe) doesn't
                # dominate the BCS group average.
                entry[key] = {
                    "median": round(float(sub.median()), 3),
                    "mean": round(float(sub.mean()), 3),
                    "se": round(float(sub.std(ddof=1) / math.sqrt(len(sub))), 3) if len(sub) > 1 else 0.0,
                    "n": int(len(sub)),
                }
        rows.append(entry)
    out = {"metrics": rows, "n_bcs": int((df["group"] == "BCS").sum()),
           "n_nyse_lse": int((df["group"] == "NYSE/LSE").sum())}
    (D3 / "metrics_grouped.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"  wrote metrics_grouped.json ({len(rows)} metrics)")


# ---------------------------------------------------------------------------
# 2) sharpe_by_etf.json — sorted horizontal bar
# ---------------------------------------------------------------------------
def make_sharpe_by_etf() -> None:
    df = pd.read_csv(PROC / "metrics" / "etf_metrics.csv")
    df["group"] = df["etf"].map(_jurisdiction)
    df = df.sort_values("sharpe", ascending=False)
    rows = [
        {
            "etf": row["etf"],
            "sharpe": round(float(row["sharpe"]), 3),
            "sortino": round(float(row["sortino"]), 3) if pd.notna(row.get("sortino")) else None,
            "alpha": round(float(row["jensen_alpha_annual_pct"]), 2) if pd.notna(row.get("jensen_alpha_annual_pct")) else None,
            "vol": round(float(row["vol_annual_pct"]), 2),
            "group": row["group"],
            "color": _group_color(row["group"]),
        }
        for _, row in df.iterrows()
    ]
    (D3 / "sharpe_by_etf.json").write_text(
        json.dumps({"etfs": rows}, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"  wrote sharpe_by_etf.json ({len(rows)} ETFs)")


# ---------------------------------------------------------------------------
# 3) smart_beta_mirage.json — scatter alpha (FF5F) vs tracking error
# ---------------------------------------------------------------------------
def make_smart_beta_mirage() -> None:
    df_m = pd.read_csv(PROC / "metrics" / "etf_metrics.csv")
    df_r = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
    # Pull FF5F alpha (annualized) for each ETF from regressions
    ff5 = df_r[df_r["model"] == "FF5F"][["etf", "alpha_pct_m", "alpha_t", "alpha_p"]].copy()
    ff5["alpha_annual_pct"] = ff5["alpha_pct_m"] * 12.0
    merged = df_m.merge(ff5[["etf", "alpha_annual_pct", "alpha_t", "alpha_p"]], on="etf", how="inner")
    merged["group"] = merged["etf"].map(_jurisdiction)
    rows = [
        {
            "etf": row["etf"],
            "alpha_annual_pct": round(float(row["alpha_annual_pct"]), 2),
            "alpha_t": round(float(row["alpha_t"]), 2),
            "alpha_p": round(float(row["alpha_p"]), 3),
            "alpha_significant": bool(row["alpha_p"] < 0.05),
            "tracking_error_pct": round(float(row["tracking_error_annual_pct"]), 2),
            "vol_pct": round(float(row["vol_annual_pct"]), 2),
            "sharpe": round(float(row["sharpe"]), 3),
            "group": row["group"],
            "color": _group_color(row["group"]),
        }
        for _, row in merged.iterrows()
    ]
    # Add a quick summary stat
    n_pos = sum(1 for r in rows if r["alpha_annual_pct"] > 0)
    n_sig = sum(1 for r in rows if r["alpha_significant"])
    out = {
        "etfs": rows,
        "summary": {
            "n_total": len(rows),
            "n_positive_alpha": n_pos,
            "n_significant_alpha": n_sig,
            "median_alpha_annual_pct": round(float(np.median([r["alpha_annual_pct"] for r in rows])), 2),
        }
    }
    (D3 / "smart_beta_mirage.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"  wrote smart_beta_mirage.json ({len(rows)} ETFs, {n_sig} significant)")


# ---------------------------------------------------------------------------
# 4) factors_corr.json — 5x5 Pearson correlation matrix of FF5F factors
# ---------------------------------------------------------------------------
def make_factors_corr() -> None:
    df = pd.read_csv(PROC / "em_factors.csv", parse_dates=["Date"])
    # Use only the FF5F core factors (Mkt-RF, SMB, HML, RMW, CMA)
    factor_cols = ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]
    sub = df[factor_cols].apply(pd.to_numeric, errors="coerce").dropna()
    corr = sub.corr().round(3)
    matrix = []
    for i, fa in enumerate(factor_cols):
        for j, fb in enumerate(factor_cols):
            matrix.append({
                "x": fa, "y": fb,
                "v": float(corr.iloc[i, j]),
            })
    # also produce scatter data: pairwise of the 2 most correlated factors
    out = {
        "factors": factor_cols,
        "matrix": matrix,
        "n_obs": int(len(sub)),
    }
    (D3 / "factors_corr.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"  wrote factors_corr.json ({len(factor_cols)}x{len(factor_cols)} matrix, n={len(sub)} obs)")


def main() -> int:
    print("=" * 60)
    print("EXTRA D3 DATA PREP for v4.4 (fills empty sections)")
    print("=" * 60)
    print("\n[1] metrics_grouped.json (BCS vs NYSE/LSE per metric)")
    make_metrics_grouped()
    print("\n[2] sharpe_by_etf.json (Sharpe per ETF, sorted)")
    make_sharpe_by_etf()
    print("\n[3] smart_beta_mirage.json (FF5F alpha vs tracking error)")
    make_smart_beta_mirage()
    print("\n[4] factors_corr.json (FF5F factor correlation matrix)")
    make_factors_corr()
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
