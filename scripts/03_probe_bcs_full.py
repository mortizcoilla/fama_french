#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Probe all 12 BCS ETF on Yahoo Finance (.SN suffix)."""
from __future__ import annotations

import sys
import time

import pandas as pd
import yfinance as yf

# BCS ETF universe — try all reasonable Yahoo tickers for each
BCS_PROBES = [
    ("IT NOW S&P IPSA",              ["CFMITNIPSA.SN", "ITNOW.SN", "CFMITNOWIPSA.SN", "ITPSASN.SN"]),
    ("IT NOW S&P IPSA ESG",          ["CFMESGIPSA.SN", "ITNOWESG.SN", "ITESG.SN", "CFMESG.SN"]),
    ("IT NOW S&P/CLX Chile Dividend",["CFMITNCDIV.SN", "CFDIVCH.SN", "ITDIV.SN", "CFMITNOWDIV.SN"]),
    ("ETF Singular Chile Corp",      ["CFICHCCR.SN", "CHILCOCORP.SN", "CHCORP.SN", "SINGCORP.SN"]),
    ("ETF Singular Chile LP",        ["CFICHLPLAZO.SN", "CHILPZO.SN", "SINGLP.SN", "CFICHLPL.SN"]),
    ("ETF Singular Chile CP",        ["CFICHCORPLA.SN", "CHILCP.SN", "SINGCP.SN", "CFICHLCSN.SN"]),
    ("ETF Singular Chile CP USD",    ["CFICHCPLUS.SN", "CHLCPUSD.SN", "SINGCPUSD.SN", "CFICHLUSD.SN"]),
    ("ETF Singular Global Equities", ["CFIGLOBAL.SN", "GLBOEQ.SN", "SINGGE.SN", "CFISINGGE.SN"]),
    ("ETF Singular S&P 500",         ["CFISP500.SN", "SP500CH.SN", "SINGSP500.SN", "CFISNP.SN"]),
    ("ETF Singular NASDAQ 100",      ["CFINASDAQ.SN", "NDX100CH.SN", "SINGNDX.SN", "CFINAS100.SN"]),
    ("ETF Singular Global Corporates",["CFIGLOBCORP.SN", "GLOCORP.SN", "SINGGCORP.SN", "CFIGLOBOCORP.SN"]),
    ("ECH BCS cross-listing (CLP)",  ["ECH.SN", "ECHCL.SN"]),
]


def main() -> int:
    results: list[tuple[str, str | None, int, str, float | None]] = []
    for name, candidates in BCS_PROBES:
        best: tuple[str, int, str, float] | None = None
        for t in candidates:
            try:
                d = yf.download(
                    t,
                    start="2018-01-01",
                    end="2026-07-31",
                    interval="1mo",
                    progress=False,
                    auto_adjust=False,
                )
                if d is None or len(d) < 24:
                    continue
                if isinstance(d.columns, pd.MultiIndex):
                    d.columns = [c[0] for c in d.columns]
                last_close = float(d["Close"].iloc[-1])
                first_date = d.index[0].strftime("%Y-%m-%d")
                last_date = d.index[-1].strftime("%Y-%m-%d")
                cand = (t, len(d), first_date, last_close)
                if best is None or len(d) > best[1]:
                    best = (t, len(d), last_date, last_close)
                    if best[1] >= 100:
                        break  # 100+ months of data is plenty
            except Exception:  # noqa: BLE001
                continue
            time.sleep(0.2)
        if best is None:
            print(f"MISS   {name:42s}  (none of the {len(candidates)} tickers worked)")
            results.append((name, None, 0, "", None))
        else:
            t, n, ld, lc = best
            print(f"HIT    {name:42s}  -> {t:24s}  rows={n:3d}  last={ld}  close={lc:,.2f}")
            results.append((name, t, n, ld, lc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
