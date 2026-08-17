#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Cycle 3 — Full data download + cleaning.

Inputs:
  - data/raw/kenneth_french/Emerging_5_Factors.csv (already downloaded)
  - data/raw/kenneth_french/Emerging_MOM_Factor.csv (already downloaded)
  - data/raw/nyse_lse/*.csv (12 tickers, already downloaded)

Outputs:
  - data/raw/bcs/*.csv (7 BCS tickers + USDCLP)
  - data/processed/etf_returns.csv (long format, all 19 ETF)
  - data/processed/em_factors.csv (clean, with Date index)
  - data/processed/etf_returns_wide.csv (wide format, ETF x month)
  - data/processed/data_dictionary.md (auto-generated)
"""

from __future__ import annotations

import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import yfinance as yf

warnings.filterwarnings("ignore", category=FutureWarning)

BASE = Path(r"C:\\Workspace\\Fama-French\working\data")
RAW = BASE / "raw"
PROC = BASE / "processed"
BCS_DIR = RAW / "bcs"
BCS_DIR.mkdir(parents=True, exist_ok=True)
PROC.mkdir(parents=True, exist_ok=True)

START = "2010-01-01"
END = "2026-07-31"

# Confirmed BCS tickers (7/12 universe)
BCS_TICKERS = {
    "BCS-01 IT NOW S&P IPSA":          "CFMITNIPSA.SN",
    "BCS-03 IT NOW Chile Dividend":    "CFIETFCD.SN",
    "BCS-04 Singular Chile Corp":      "CFIETFCC.SN",
    "BCS-08 Singular Global Equities": "CFIETFGE.SN",
    "BCS-10 Singular NASDAQ 100":      "CFINASDAQ.SN",
    "BCS-11 Singular Global Corp":     "CFIGC.SN",
    "BCS-12 ECH BCS (CLP)":            "ECH.SN",
}

# 5 BCS ETF that ARE in the thesis universe but could NOT be downloaded from Yahoo
BCS_MISSING = {
    "BCS-02 IT NOW S&P IPSA ESG":      "CFMESGIPSA.SN (búsqueda fallida en Yahoo)",
    "BCS-05 Singular Chile LP":        "CFIETFLP.SN (búsqueda fallida en Yahoo)",
    "BCS-06 Singular Chile CP":        "CFIETFRFLP.SN (búsqueda fallida en Yahoo)",
    "BCS-07 Singular Chile CP USD":    "no ticker Yahoo disponible",
    "BCS-09 Singular S&P 500":         "CFIETFUSA.SN (búsqueda fallida en Yahoo)",
}

# 12 NYSE/LSE tickers (already on disk)
NYSE_LSE_FILES = {
    "NYSE-01 ECH (USD)":   "ECH.csv",
    "NYSE-02 ILF":         "ILF.csv",
    "NYSE-03 EWZ":         "EWZ.csv",
    "NYSE-04 EWW":         "EWW.csv",
    "NYSE-05 ARGT":        "ARGT.csv",
    "NYSE-06 EEM":         "EEM.csv",
    "NYSE-07 VWO":         "VWO.csv",
    "NYSE-08 IEMG":        "IEMG.csv",
    "NYSE-09 FRDM":        "FRDM.csv",
    "NYSE-10 EMXC":        "EMXC.csv",
    "LSE-11 LTAM":         "LTAM_L.csv",
    "LSE-12 EIMI":         "EIMI_L.csv",
}

# Currency
FX_TICKER = "CLP=X"  # USD/CLP


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def download_yahoo(ticker: str, out_dir: Path, start: str, end: str) -> pd.DataFrame | None:
    target = out_dir / f"{ticker.replace('.', '_').replace('=', '_')}.csv"
    try:
        df = yf.download(
            ticker,
            start=start,
            end=end,
            interval="1mo",
            auto_adjust=False,
            progress=False,
        )
        if df is None or df.empty:
            print(f"  EMPTY  {ticker}")
            return None
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = [c[0] for c in df.columns]
        df = df.reset_index()
        df.to_csv(target, index=False)
        return df
    except Exception as e:  # noqa: BLE001
        print(f"  ERR    {ticker}: {e}")
        return None


def load_yahoo_csv(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    # Find date column
    date_col = next((c for c in df.columns if c.lower() in ("date", "datetime", "period")), df.columns[0])
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.set_index(date_col).sort_index()
    # Find close column
    close_col = next(
        (c for c in df.columns if c.lower() in ("close", "adj close", "adjclose")),
        df.columns[0],
    )
    return df[[close_col]].rename(columns={close_col: "Close"})


# ---------------------------------------------------------------------------
# 1) BCS downloads
# ---------------------------------------------------------------------------
def download_bcs() -> None:
    print("\n=== BCS downloads ===")
    for label, ticker in BCS_TICKERS.items():
        print(f"  {label:38s} -> {ticker}")
        download_yahoo(ticker, BCS_DIR, START, END)
        time.sleep(0.3)

    print(f"\n  USD/CLP ({FX_TICKER})")
    download_yahoo(FX_TICKER, BCS_DIR, START, END)


# ---------------------------------------------------------------------------
# 2) Parse Kenneth French CSVs
# ---------------------------------------------------------------------------
def parse_kf_csv(path: Path) -> pd.DataFrame:
    """Read Kenneth French CSVs (skip descriptive header rows)."""
    with open(path, "r") as f:
        lines = f.readlines()
    # Find the line that starts with ',' (column headers)
    for i, line in enumerate(lines):
        if line.strip().startswith(","):
            header_line = i
            break
    else:
        raise ValueError(f"No header found in {path}")
    df = pd.read_csv(path, skiprows=header_line)
    # First column is the YYYYMM date
    df.columns = [c.strip() for c in df.columns]
    date_col = df.columns[0]
    df[date_col] = df[date_col].astype(str).str.strip()
    df = df[df[date_col].str.match(r"^\d{6}$", na=False)].copy()
    df["Date"] = pd.to_datetime(df[date_col], format="%Y%m") + pd.offsets.MonthEnd(0)
    df = df.set_index("Date").drop(columns=[date_col])
    df = df.apply(pd.to_numeric, errors="coerce")
    # Replace -99.99 (missing) with NaN
    df = df.replace(-99.99, np.nan)
    return df


# ---------------------------------------------------------------------------
# 3) Build unified return matrix
# ---------------------------------------------------------------------------
def build_returns() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return (em_factors, etf_returns_wide, etf_returns_long, fx)."""
    # EM factors
    em5 = parse_kf_csv(RAW / "kenneth_french" / "Emerging_5_Factors.csv")
    emmom = parse_kf_csv(RAW / "kenneth_french" / "Emerging_MOM_Factor.csv")
    # The MOM file is WML (winners minus losers), but its column is named "WML"
    # Rename to "Mom" to match the convention.
    emmom = emmom.rename(columns={emmom.columns[0]: "Mom"})
    em = em5.join(emmom, how="outer")
    # Keep only Mkt-RF, SMB, HML, RMW, CMA, RF, Mom
    keep = [c for c in ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "RF", "Mom"] if c in em.columns]
    em = em[keep]
    print(f"\nEM factors: {em.shape[0]} months, cols={list(em.columns)}")
    print(f"  range: {em.index.min().date()} -> {em.index.max().date()}")
    em.to_csv(PROC / "em_factors.csv")

    # FX
    fx_path = BCS_DIR / f"{FX_TICKER.replace('=', '_')}.csv"
    fx = load_yahoo_csv(fx_path)
    fx_ret = fx.pct_change().rename(columns={"Close": "USDCLP_ret"})
    print(f"USD/CLP: {fx.shape[0]} months, last_close={fx['Close'].iloc[-1]:.2f}")

    # Build returns dict
    returns_dict: dict[str, pd.Series] = {}

    # NYSE/LSE
    for label, fname in NYSE_LSE_FILES.items():
        path = RAW / "nyse_lse" / fname
        if not path.exists():
            print(f"  MISS  {label}: {path.name}")
            continue
        df = load_yahoo_csv(path)
        # Use Adj Close if present
        ret = df["Close"].pct_change()
        returns_dict[label] = ret
        print(f"  {label:38s}  rows={len(ret):3d}  first={ret.index[0].date()}  last={ret.index[-1].date()}")

    # BCS
    for label, ticker in BCS_TICKERS.items():
        fname = f"{ticker.replace('.', '_')}.csv"
        path = BCS_DIR / fname
        if not path.exists():
            print(f"  MISS  {label}: {path.name}")
            continue
        df = load_yahoo_csv(path)
        ret = df["Close"].pct_change()
        returns_dict[label] = ret
        print(f"  {label:38s}  rows={len(ret):3d}  first={ret.index[0].date()}  last={ret.index[-1].date()}")

    # Wide DataFrame
    wide = pd.DataFrame(returns_dict)
    wide = wide.sort_index()

    # Long format
    long = (
        wide.reset_index()
        .melt(id_vars=wide.index.name or "index", var_name="etf", value_name="ret")
        .rename(columns={wide.index.name or "index": "date"})
        .dropna(subset=["ret"])
    )

    wide.to_csv(PROC / "etf_returns_wide.csv", index_label="date")
    long.to_csv(PROC / "etf_returns_long.csv", index=False)
    fx_ret.to_csv(PROC / "usdclp_returns.csv", index_label="date")
    fx.to_csv(PROC / "usdclp_levels.csv", index_label="date")

    print(f"\nETF returns wide: {wide.shape[0]} months x {wide.shape[1]} ETF")
    print(f"  range: {wide.index.min().date()} -> {wide.index.max().date()}")
    print(f"  non-null obs: {wide.notna().sum().sum():,}")

    return em, wide, long


# ---------------------------------------------------------------------------
# 4) Data dictionary
# ---------------------------------------------------------------------------
def write_data_dictionary(em: pd.DataFrame, wide: pd.DataFrame, fx: pd.DataFrame) -> None:
    lines: list[str] = []
    lines.append("# Data dictionary — Cycle 3 raw and processed datasets")
    lines.append("")
    lines.append("Generated automatically by `05_download_full.py` on 2026-08-02.")
    lines.append("")
    lines.append("## 1. EM factors (Kenneth French Data Library)")
    lines.append("")
    lines.append("- **Source:** `https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html`")
    lines.append("- **Files:** `data/raw/kenneth_french/Emerging_5_Factors.csv`,")
    lines.append("  `data/raw/kenneth_french/Emerging_MOM_Factor.csv`")
    lines.append("- **Processed:** `data/processed/em_factors.csv`")
    lines.append(f"- **Observations:** {em.shape[0]} months,")
    lines.append(f"  range {em.index.min().date()} → {em.index.max().date()}")
    lines.append("- **Columns:**")
    for c in em.columns:
        lines.append(f"  - `{c}` — {c} (monthly return, % except RF which is monthly rate %)")
    lines.append("")
    lines.append("## 2. ETF prices (Yahoo Finance)")
    lines.append("")
    lines.append(f"- **Raw:** `data/raw/nyse_lse/*.csv` (12 files), `data/raw/bcs/*.csv` ({len(BCS_TICKERS)} files)")
    lines.append("- **Processed returns:** `data/processed/etf_returns_wide.csv` (wide), `etf_returns_long.csv` (long)")
    lines.append(f"- **Wide shape:** {wide.shape[0]} months x {wide.shape[1]} ETF")
    lines.append("")
    lines.append("### Confirmed (19 ETF)")
    lines.append("")
    lines.append("**NYSE / LSE (12):**")
    for k in NYSE_LSE_FILES:
        if k in wide.columns:
            n = wide[k].notna().sum()
            first = wide[k].dropna().index.min().date() if n else "n/a"
            last = wide[k].dropna().index.max().date() if n else "n/a"
            lines.append(f"  - `{k}` — {n} obs, {first} → {last}")
    lines.append("")
    lines.append("**BCS (7):**")
    for k in BCS_TICKERS:
        if k in wide.columns:
            n = wide[k].notna().sum()
            first = wide[k].dropna().index.min().date() if n else "n/a"
            last = wide[k].dropna().index.max().date() if n else "n/a"
            lines.append(f"  - `{k}` — {n} obs, {first} → {last}")
    lines.append("")
    lines.append("### Not downloaded (5 BCS ETF — data limitation)")
    lines.append("")
    lines.append("The following BCS ETF are in the thesis universe (per `etf_universe.md`)")
    lines.append("but could not be sourced from Yahoo Finance. They trade OTC on BCS with")
    lines.append("low volume and Yahoo does not carry their price history. Documented in cap 4")
    lines.append("as a data limitation; the analysis runs on the 19 confirmed ETF.")
    lines.append("")
    for k, v in BCS_MISSING.items():
        lines.append(f"  - `{k}` — {v}")
    lines.append("")
    lines.append("## 3. FX")
    lines.append("")
    lines.append(f"- **Raw:** `data/raw/bcs/{FX_TICKER.replace('=', '_')}.csv` (USD/CLP)")
    lines.append("- **Processed:** `data/processed/usdclp_levels.csv` (level), `usdclp_returns.csv` (return)")
    lines.append(f"- **Last level:** {float(fx['Close'].iloc[-1]):,.2f} CLP per USD (as of {fx.index[-1].date()})")
    lines.append("")
    (PROC / "data_dictionary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\nWrote data/processed/data_dictionary.md")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> int:
    download_bcs()
    em, wide, long = build_returns()
    fx = load_yahoo_csv(BCS_DIR / f"{FX_TICKER.replace('=', '_')}.csv")
    write_data_dictionary(em, wide, fx)
    print("\nDONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
