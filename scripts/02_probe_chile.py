#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Probe Yahoo Finance for Chilean ETF cross-listings."""
from __future__ import annotations

import sys

import pandas as pd
import yfinance as yf

CANDIDATES = [
    "ECH.SN",  # ECH on Santiago, CLP (Yahoo convention)
    "ECH.Santiago",
    "ECH.MX",  # ECH on BMV Mexico
    "ECHCL.SN",
    "ECH.CL",
    "CFMITNIPSA.SN",
    "CFICHCCR.SN",
]


def main() -> int:
    for t in CANDIDATES:
        try:
            d = yf.download(
                t,
                start="2020-01-01",
                end="2026-07-31",
                interval="1mo",
                progress=False,
                auto_adjust=False,
            )
            if d is None or len(d) == 0:
                print(f"EMPTY  {t}")
                continue
            if isinstance(d.columns, pd.MultiIndex):
                d.columns = [c[0] for c in d.columns]
            last_close = float(d["Close"].iloc[-1])
            print(
                f"OK     {t}: rows={len(d)} "
                f"first={d.index[0].strftime('%Y-%m-%d')} "
                f"last={d.index[-1].strftime('%Y-%m-%d')} "
                f"close={last_close:,.2f}"
            )
        except Exception as e:  # noqa: BLE001
            print(f"ERR    {t}: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
