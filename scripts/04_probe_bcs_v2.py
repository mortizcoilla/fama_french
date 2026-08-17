#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Probe the official BCS nemotécnicos for the 9 missing BCS ETF.

Source: Boletin Bursatil BCS 01-07-2026, https://cibe.bolsadesantiago.com/.
"""
from __future__ import annotations

import sys
import time

import pandas as pd
import yfinance as yf

# New probes based on BCS boletin nemotécnicos
BCS_PROBES_V2 = [
    ("BCS-02 IT NOW S&P IPSA ESG",         ["CFIETFIPSA.SN", "CFMESGIPSA.SN"]),
    ("BCS-03 IT NOW Chile Dividend",       ["CFIETFCD.SN", "CFDIVCHI.SN"]),
    ("BCS-04 Singular Chile Corp",         ["CFIETFCC.SN", "CFICHCCR.SN", "CFIGC.SN"]),
    ("BCS-05 Singular Chile LP",           ["CFIETFLP.SN", "CFIETFRFLP.SN", "CFIBTETFMP.SN"]),
    ("BCS-06 Singular Chile CP",           ["CFIETFRFLP.SN", "CFICHCP.SN", "CFIBTETFTW.SN"]),
    ("BCS-07 Singular Chile CP USD",       ["CFIETFUSD.SN", "CFIUSDFIJA.SN", "CFIUSDBRF.SN"]),
    ("BCS-08 Singular Global Equities",    ["CFIETFGE.SN", "CFIGE.SN"]),
    ("BCS-09 Singular S&P 500",            ["CFIETFUSA.SN", "CFISP500.SN"]),
    ("BCS-11 Singular Global Corporates",  ["CFIGC.SN", "CFIGLCORP.SN", "CFIBCHBLEN.SN"]),
]


def main() -> int:
    hits = 0
    for name, candidates in BCS_PROBES_V2:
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
                if d is None or len(d) < 12:
                    continue
                if isinstance(d.columns, pd.MultiIndex):
                    d.columns = [c[0] for c in d.columns]
                last_close = float(d["Close"].iloc[-1])
                last_date = d.index[-1].strftime("%Y-%m-%d")
                cand = (t, len(d), last_date, last_close)
                if best is None or len(d) > best[1]:
                    best = cand
                    if best[1] >= 60:
                        break
            except Exception:  # noqa: BLE001
                continue
            time.sleep(0.2)
        if best is None:
            print(f"MISS   {name:42s}  (no ticker returned >=12 obs)")
        else:
            t, n, ld, lc = best
            print(f"HIT    {name:42s}  -> {t:24s}  rows={n:3d}  last={ld}  close={lc:,.2f}")
            hits += 1
    print()
    print(f"Total: {hits}/{len(BCS_PROBES_V2)} new BCS hits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
