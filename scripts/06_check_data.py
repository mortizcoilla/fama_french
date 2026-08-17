#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick sanity check on processed data."""
from __future__ import annotations

import pandas as pd

em = pd.read_csv(
    r"C:\\Workspace\\Fama-French\working\data\processed\em_factors.csv",
    index_col=0,
    parse_dates=True,
)
etf = pd.read_csv(
    r"C:\\Workspace\\Fama-French\working\data\processed\etf_returns_wide.csv",
    index_col=0,
    parse_dates=True,
)

print("=" * 60)
print("EM FACTORS (Kenneth French Emerging Markets)")
print("=" * 60)
print(f"Months: {em.shape[0]}  range: {em.index.min().date()} -> {em.index.max().date()}")
print(f"Columns: {list(em.columns)}")
print(f"NaN per col: {em.isna().sum().to_dict()}")
print()
print(em.describe().round(3))
print()
print("First 3 obs:")
print(em.head(3).round(3))
print()
print("Last 3 obs:")
print(em.tail(3).round(3))

print()
print("=" * 60)
print("ETF RETURNS (19 ETF)")
print("=" * 60)
print(f"Months: {etf.shape[0]}  range: {etf.index.min().date()} -> {etf.index.max().date()}")
print(f"Columns: {list(etf.columns)}")
print(f"NaN per col: {etf.isna().sum().to_dict()}")
print()
print(etf.describe().T.round(4))
print()
print("First 3 obs of first 5 ETF:")
print(etf.iloc[:3, :5].round(4))
print()
print("Last 3 obs of first 5 ETF:")
print(etf.iloc[-3:, :5].round(4))

# Cross-check: alignment between EM and ETF
em_idx = em.index
etf_idx = etf.index
common = em_idx.intersection(etf_idx)
print(f"Common months: {len(common)}  (from {common.min().date()} to {common.max().date()})")
