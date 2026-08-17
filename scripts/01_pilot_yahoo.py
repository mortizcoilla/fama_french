#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Pilot: download Kenneth French Emerging Markets factors + Yahoo Finance prices
for the 12 NYSE/LSE ETF + ECH (USD/CLP).

This script is the smoke test before scaling to all 24 ETF.

Outputs (in working/data/raw/):
  - kenneth_french/EM_5_Factors.csv
  - kenneth_french/EM_Mom_Factor.csv
  - nyse_lse/<TICKER>.csv (12 tickers + ECH)
"""

from __future__ import annotations

import io
import sys
import time
import urllib.request
from pathlib import Path

import pandas as pd
import yfinance as yf

BASE = Path(r"C:\\Workspace\\Fama-French\working\data\raw")
KF_DIR = BASE / "kenneth_french"
YF_DIR = BASE / "nyse_lse"
KF_DIR.mkdir(parents=True, exist_ok=True)
YF_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# 1) Kenneth French Data Library — Emerging Markets 5 Factors + EM Momentum
# ---------------------------------------------------------------------------
# Direct download URLs (no auth, served as zipped CSV).
# Historical EM 5 factors (CSV): zip contains monthly file.
KF_EM5_URL = (
    "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/"
    "ftp/Emerging_5_Factors_CSV.zip"
)
KF_EMMOM_URL = (
    "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/"
    "ftp/Emerging_MOM_Factor_CSV.zip"
)


def download_kenneth_french(url: str, out_dir: Path) -> Path:
    print(f"[KF] downloading {url}")
    out = out_dir / Path(url).name
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 FamaFrenchThesis"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    out.write_bytes(data)
    print(f"[KF] saved {out.name} ({len(data):,} bytes)")
    return out


def extract_zip(zip_path: Path) -> list[Path]:
    import zipfile
    extracted: list[Path] = []
    with zipfile.ZipFile(zip_path, "r") as z:
        for member in z.namelist():
            target = zip_path.parent / Path(member).name
            with z.open(member) as src, open(target, "wb") as dst:
                dst.write(src.read())
            extracted.append(target)
            print(f"[KF] extracted {target.name}")
    return extracted


# ---------------------------------------------------------------------------
# 2) Yahoo Finance — pilot for the 12 NYSE/LSE tickers + ECH (USD)
# ---------------------------------------------------------------------------
# Universe from etf_universe.md
TICKERS_NYSE_LSE = [
    "ECH",   # iShares MSCI Chile (NYSE Arca, USD)
    "ILF",   # iShares Latin America 40
    "EWZ",   # iShares MSCI Brazil
    "EWW",   # iShares MSCI Mexico
    "ARGT",  # Global X MSCI Argentina
    "EEM",   # iShares MSCI Emerging Markets
    "VWO",   # Vanguard FTSE Emerging Markets
    "IEMG",  # iShares Core MSCI Emerging Markets
    "FRDM",  # Freedom 100 Emerging Markets
    "EMXC",  # iShares MSCI EM ex China
    "LTAM.L",  # iShares MSCI EM Latin America UCITS (LSE, GBX)
    "EIMI.L",  # iShares Core MSCI EM IMI UCITS (LSE, USD)
]

START = "2010-01-01"
END = "2026-07-31"


def download_yahoo(ticker: str, out_dir: Path) -> Path | None:
    target = out_dir / f"{ticker.replace('.', '_')}.csv"
    print(f"[YF] {ticker} -> {target.name}")
    try:
        df = yf.download(
            ticker,
            start=START,
            end=END,
            interval="1mo",
            auto_adjust=False,
            progress=False,
        )
        if df is None or df.empty:
            print(f"  [YF] EMPTY for {ticker}")
            return None
        # yfinance MultiIndex columns -> flatten
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = [c[0] for c in df.columns]
        df = df.reset_index()
        df.to_csv(target, index=False)
        print(f"  [YF] {ticker} rows={len(df)} last={df['Date'].iloc[-1].date()}")
        return target
    except Exception as e:  # noqa: BLE001
        print(f"  [YF] ERROR {ticker}: {e}")
        return None


def main() -> int:
    print("=" * 60)
    print("CYCLE 3 PILOT — Kenneth French + Yahoo Finance smoke test")
    print("=" * 60)

    # KF
    z1 = download_kenneth_french(KF_EM5_URL, KF_DIR)
    z2 = download_kenneth_french(KF_EMMOM_URL, KF_DIR)
    extract_zip(z1)
    extract_zip(z2)

    # Yahoo
    ok = 0
    for t in TICKERS_NYSE_LSE:
        if download_yahoo(t, YF_DIR) is not None:
            ok += 1
        time.sleep(0.3)

    print()
    print(f"[YF] downloaded {ok}/{len(TICKERS_NYSE_LSE)} tickers OK")
    return 0 if ok >= 10 else 1


if __name__ == "__main__":
    sys.exit(main())
