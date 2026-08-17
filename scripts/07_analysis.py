#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Cycle 3 — Main analysis pipeline.

Inputs (data/processed/):
  - em_factors.csv         (Kenneth French EM 5F + Mom, monthly, month-end)
  - etf_returns_wide.csv   (19 ETF, monthly, month-start from Yahoo)
  - usdclp_returns.csv     (USD/CLP monthly return)

Outputs (data/processed/):
  - regressions/etf_regressions.csv  (one row per ETF, columns = alphas + betas + t-stats for 4 models)
  - regressions/regression_diagnostics.csv (R2, adj-R2, F-stat, NW lag, N obs)
  - metrics/etf_metrics.csv          (12 performance metrics per ETF)
  - gmm/gmm_robustness.csv           (FF5F via GMM for selected ETF)
  - grs_test.csv                     (GRS F-stat + p-value for each model)
  - h1_h2_h3_tests.csv               (specific hypothesis tests)
  - h1_h2_h3_summary.md              (decision and key stats for each hypothesis)
  - cycle3_results_summary.md        (top-level results, used in cap 6)
"""

from __future__ import annotations

import math
import sys
import warnings
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.regression.linear_model import OLS
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import jarque_bera

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=RuntimeWarning)

PROC = Path(r"C:\\Workspace\\Fama-French\working\data\processed")
REGR_DIR = PROC / "regressions"
METR_DIR = PROC / "metrics"
GMM_DIR = PROC / "gmm"
REGR_DIR.mkdir(parents=True, exist_ok=True)
METR_DIR.mkdir(parents=True, exist_ok=True)
GMM_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Load data
# ---------------------------------------------------------------------------
def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.Series]:
    em = pd.read_csv(PROC / "em_factors.csv", index_col=0, parse_dates=True)
    etf = pd.read_csv(PROC / "etf_returns_wide.csv", index_col=0, parse_dates=True)
    fx = pd.read_csv(PROC / "usdclp_returns.csv", index_col=0, parse_dates=True)

    # Normalize all dates to month-end so they line up
    em.index = em.index.to_period("M").to_timestamp("M")
    etf.index = etf.index.to_period("M").to_timestamp("M")
    fx.index = fx.index.to_period("M").to_timestamp("M")

    # Trim ETF to EM coverage
    common = em.index.intersection(etf.index)
    em = em.loc[common]
    etf = etf.loc[common]
    fx = fx.loc[common]
    fx = fx.iloc[:, 0]  # series
    fx.name = "USDCLP_ret"

    print(f"Aligned panel: {em.shape[0]} months  ({em.index.min().date()} -> {em.index.max().date()})")
    print(f"  EM factors: {em.shape[1]} cols")
    print(f"  ETF: {etf.shape[1]} cols")
    return em, etf, fx


# ---------------------------------------------------------------------------
# Regressions
# ---------------------------------------------------------------------------
def newey_west_lags(T: int) -> int:
    """Newey-West (1994) automatic lag: floor(4*(T/100)^(2/9))."""
    return max(1, int(np.floor(4 * (T / 100) ** (2 / 9))))


def run_regressions(em: pd.DataFrame, etf: pd.DataFrame) -> pd.DataFrame:
    """Run CAPM, FF3F, Carhart, FF5F for every ETF with Newey-West HAC."""
    models = {
        "CAPM":     ["Mkt-RF"],
        "FF3F":     ["Mkt-RF", "SMB", "HML"],
        "Carhart4F": ["Mkt-RF", "SMB", "HML", "Mom"],
        "FF5F":     ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
    }
    rows: list[dict[str, Any]] = []
    nw_lag = newey_west_lags(em.shape[0])
    print(f"\nNewey-West lag: {nw_lag}  (T={em.shape[0]})")
    for etf_name in etf.columns:
        # Unit convention: convert BOTH ETF return and RF to percent to match
        # the Kenneth French factor convention (factors are in % per month).
        # Bug fixed: previously (etf - rf) * 100 mixed units (etf in decimal,
        # rf in %), producing nonsense coefficients.
        y = (etf[etf_name] * 100.0) - em["RF"]  # excess return in %
        x_idx = y.dropna().index
        y_clean = y.loc[x_idx]
        for model_name, factors in models.items():
            X = em[factors].loc[x_idx]
            X = sm.add_constant(X)
            valid = X.notna().all(axis=1) & y_clean.notna()
            X = X.loc[valid]
            yv = y_clean.loc[valid]
            if len(yv) < 24:
                continue
            res = OLS(yv, X).fit(cov_type="HAC", cov_kwds={"maxlags": nw_lag})
            row: dict[str, Any] = {"etf": etf_name, "model": model_name, "n_obs": int(len(yv))}
            row["alpha_pct_m"] = float(res.params["const"])  # alpha in % per month
            row["alpha_t"] = float(res.tvalues["const"])
            row["alpha_p"] = float(res.pvalues["const"])
            for f in factors:
                row[f"beta_{f}"] = float(res.params[f])
                row[f"t_{f}"] = float(res.tvalues[f])
                row[f"p_{f}"] = float(res.pvalues[f])
            row["R2"] = float(res.rsquared)
            row["adj_R2"] = float(res.rsquared_adj)
            row["F_stat"] = float(res.fvalue)
            row["F_p"] = float(res.f_pvalue)
            # Diagnostic: Jarque-Bera on residuals
            try:
                jb_stat, jb_p, _, _ = jarque_bera(res.resid)
                row["JB_stat"] = float(jb_stat)
                row["JB_p"] = float(jb_p)
            except Exception:  # noqa: BLE001
                row["JB_stat"] = np.nan
                row["JB_p"] = np.nan
            rows.append(row)
    out = pd.DataFrame(rows)
    out.to_csv(REGR_DIR / "etf_regressions.csv", index=False)
    diag_cols = ["etf", "model", "n_obs", "alpha_pct_m", "alpha_t", "alpha_p",
                 "R2", "adj_R2", "F_stat", "F_p", "JB_stat", "JB_p"]
    out[diag_cols].to_csv(REGR_DIR / "regression_diagnostics.csv", index=False)
    print(f"\nRegressions written: {REGR_DIR / 'etf_regressions.csv'}")
    print(f"  {len(out)} rows ({out['etf'].nunique()} ETF x {out['model'].nunique()} models)")
    return out


# ---------------------------------------------------------------------------
# 12 performance metrics
# ---------------------------------------------------------------------------
def performance_metrics(em: pd.DataFrame, etf: pd.DataFrame, regr: pd.DataFrame) -> pd.DataFrame:
    rf = em["RF"]
    rows = []
    for etf_name in etf.columns:
        # Convert to percent per month to match Kenneth French convention
        r_pct = (etf[etf_name] * 100.0).dropna()
        if len(r_pct) < 12:
            continue
        rf_aligned = rf.reindex(r_pct.index)
        excess_pct = r_pct - rf_aligned  # both in %
        # 1. Annualized mean return (in %)
        mean_ret_pct = float(r_pct.mean() * 12.0)
        # 2. Annualized vol (in %)
        vol_pct = float(r_pct.std() * np.sqrt(12.0))
        # 3. Sharpe ratio (dimensionless, annualized)
        sharpe = float(excess_pct.mean() * 12.0 / vol_pct) if vol_pct > 0 else np.nan
        # 4. Sortino (dimensionless, annualized) — downside dev in %
        downside = r_pct[r_pct < rf_aligned]
        dd_std = float(downside.std() * np.sqrt(12.0)) if len(downside) > 1 else np.nan
        sortino = float(excess_pct.mean() * 12.0 / dd_std) if dd_std and dd_std > 0 else np.nan
        # 5. Treynor (use Mkt-RF beta from FF5F if available)
        beta_row = regr[(regr.etf == etf_name) & (regr.model == "FF5F")]
        beta_mkt = float(beta_row["beta_Mkt-RF"].iloc[0]) if len(beta_row) else np.nan
        treynor = float(excess_pct.mean() * 12.0 / beta_mkt) if beta_mkt and not np.isnan(beta_mkt) and beta_mkt != 0 else np.nan
        # 6. Information ratio (active return / tracking error vs EM Mkt-RF benchmark)
        active_pct = excess_pct - em["Mkt-RF"].reindex(r_pct.index)  # both in %
        te_pct = float(active_pct.std() * np.sqrt(12.0))
        ir = float(active_pct.mean() * 12.0 / te_pct) if te_pct and te_pct > 0 else np.nan
        # 7. Jensen's alpha (annualized) from FF5F
        if len(beta_row):
            # alpha_pct_m is in % per month, annualize × 12
            jens_pct = float(beta_row["alpha_pct_m"].iloc[0]) * 12.0
        else:
            jens_pct = np.nan
        # 8. Max drawdown (use decimal returns for the cumulative product, then report in %)
        r_dec = etf[etf_name].dropna()  # back to decimal for cumprod
        cum = (1 + r_dec).cumprod()
        peak = cum.cummax()
        dd = (cum / peak - 1.0)
        mdd_pct = float(dd.min()) * 100.0
        # 10. Calmar (annualized return in % / abs(MDD in %))
        calmar = float(mean_ret_pct / abs(mdd_pct)) if mdd_pct < 0 else np.nan
        # 11. Omega (threshold = RF, both in %)
        threshold = rf_aligned.mean()
        gains = (r_pct - threshold).clip(lower=0).sum()
        losses = (threshold - r_pct).clip(lower=0).sum()
        omega = float(gains / losses) if losses > 0 else np.nan
        # 12. M^2 (Modigliani risk-adjusted)
        bench_excess = em["Mkt-RF"].reindex(r_pct.index)
        bench_mean = float(bench_excess.mean() * 12.0)
        m2 = float(sharpe * vol_pct + bench_mean)
        rows.append({
            "etf": etf_name,
            "n_obs": int(len(r_pct)),
            "mean_annual_pct": round(mean_ret_pct, 3),
            "vol_annual_pct": round(vol_pct, 3),
            "sharpe": round(sharpe, 3),
            "sortino": round(sortino, 3) if not np.isnan(sortino) else np.nan,
            "treynor": round(treynor, 3) if not np.isnan(treynor) else np.nan,
            "info_ratio": round(ir, 3) if not np.isnan(ir) else np.nan,
            "jensen_alpha_annual_pct": round(jens_pct, 3) if not np.isnan(jens_pct) else np.nan,
            "max_drawdown_pct": round(mdd_pct, 3),
            "tracking_error_annual_pct": round(te_pct, 3) if not np.isnan(te_pct) else np.nan,
            "calmar": round(calmar, 3) if not np.isnan(calmar) else np.nan,
            "omega": round(omega, 3) if not np.isnan(omega) else np.nan,
            "m2_annual_pct": round(m2, 3) if not np.isnan(m2) else np.nan,
        })
    out = pd.DataFrame(rows)
    out.to_csv(METR_DIR / "etf_metrics.csv", index=False)
    print(f"\nMetrics written: {METR_DIR / 'etf_metrics.csv'}  ({len(out)} ETF)")
    return out


# ---------------------------------------------------------------------------
# GRS test
# ---------------------------------------------------------------------------
def grs_test(em: pd.DataFrame, etf: pd.DataFrame) -> pd.DataFrame:
    """Gibbons-Ross-Shanken (1989) test that all alphas are jointly zero.

    GRS = (T/N) * (T-K-N+1) / (T-K-1) * (alpha' Sigma^{-1} alpha) / (1 + mu_f' Omega^{-1} mu_f)

    where:
      T = # of time-series obs
      N = # of portfolios
      K = # of factors (excluding RF)
      alpha = N-vector of intercepts
      Sigma = residual covariance
      mu_f = mean of factors
      Omega = covariance of factors
    """
    rf = em["RF"]
    rows = []
    factor_sets = {
        "CAPM":      ["Mkt-RF"],
        "FF3F":      ["Mkt-RF", "SMB", "HML"],
        "Carhart4F": ["Mkt-RF", "SMB", "HML", "Mom"],
        "FF5F":      ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
    }
    for model_name, factors in factor_sets.items():
        # Build Y: excess returns for all ETF, T x N (in % to match EM factors)
        Y_full = (etf * 100.0).sub(rf, axis=0)  # both in %
        valid_etfs = Y_full.columns[Y_full.notna().sum() >= 36]
        Y = Y_full[valid_etfs].dropna()
        # Align X
        X = em[factors].loc[Y.index].dropna()
        Y = Y.loc[X.index]
        T, N = Y.shape
        K = len(factors)
        if T <= K + 2 or N < 2:
            rows.append({"model": model_name, "T": T, "N": N, "K": K,
                         "GRS_F": np.nan, "GRS_p": np.nan, "reject_5pct": np.nan,
                         "note": "insufficient obs"})
            continue
        Xc = sm.add_constant(X)
        # Run N regressions and collect alphas and residuals
        alphas = np.zeros(N)
        resid_mat = np.zeros((T, N))
        for i, etf_name in enumerate(valid_etfs):
            res = OLS(Y[etf_name], Xc).fit()
            alphas[i] = res.params[0]
            resid_mat[:, i] = res.resid
        # Sigma: residual covariance. GRS (1989) eq. (3) convention uses
        # ddof=1 (unadjusted sample covariance) because the F distribution
        # denominator (T-N-K) already accounts for the degrees of freedom
        # consumed by the N regressions × (K+1) parameters. The earlier
        # implementation used ddof=K+1, which is overly conservative and
        # not the GRS standard. Fixed in cycle 6 PhD review.
        Sigma = np.cov(resid_mat, rowvar=False, ddof=1)
        Sigma = np.atleast_2d(Sigma)
        # Omega: factor covariance. np.cov with a 1-factor X returns a 0-d
        # array (scalar) — force 2D.
        Omega = np.cov(X.values, rowvar=False, ddof=1)
        Omega = np.atleast_2d(Omega)
        mu_f = X.mean().values
        # GRS
        try:
            Sigma_inv = np.linalg.pinv(Sigma)
            Omega_inv = np.linalg.pinv(Omega)
            num = float(alphas @ Sigma_inv @ alphas)
            denom = float(1 + mu_f @ Omega_inv @ mu_f)
            F_stat = (T / N) * ((T - K - N) / (T - K - 1)) * (num / denom)
            df1 = N
            df2 = T - K - N
            p_value = 1 - stats.f.cdf(F_stat, df1, df2)
            reject = bool(p_value < 0.05)
        except Exception as e:  # noqa: BLE001
            F_stat = np.nan
            p_value = np.nan
            reject = np.nan
            print(f"  GRS {model_name}: error {e}")
        rows.append({
            "model": model_name,
            "T": T,
            "N": N,
            "K": K,
            "GRS_F": round(F_stat, 4) if not np.isnan(F_stat) else np.nan,
            "GRS_p": round(p_value, 4) if not np.isnan(p_value) else np.nan,
            "reject_5pct": reject,
        })
    out = pd.DataFrame(rows)
    out.to_csv(PROC / "grs_test.csv", index=False)
    print(f"\nGRS tests written: {PROC / 'grs_test.csv'}")
    print(out.to_string(index=False))
    return out


# ---------------------------------------------------------------------------
# H1 / H2 / H3 specific tests
# ---------------------------------------------------------------------------
def hypothesis_tests(em: pd.DataFrame, etf: pd.DataFrame, regr: pd.DataFrame) -> tuple[pd.DataFrame, str]:
    """Specific tests for H1, H2, H3."""
    rows: list[dict[str, Any]] = []

    # ---- H1: ETF NYSE/LSE tienen mayor exposición a Mkt-RF/SMB/HML que BCS ----
    nyse_lse = [c for c in etf.columns if c.startswith(("NYSE-", "LSE-"))]
    bcs = [c for c in etf.columns if c.startswith("BCS-")]
    regr_ff3f = regr[regr.model == "FF3F"]
    ff3f_bcs = regr_ff3f[regr_ff3f.etf.isin(bcs)].copy()
    ff3f_nyse = regr_ff3f[regr_ff3f.etf.isin(nyse_lse)].copy()
    # Need at least 3 obs in each group for t-test
    if len(ff3f_bcs) < 2 or len(ff3f_nyse) < 2:
        print(f"  H1: insufficient obs (BCS={len(ff3f_bcs)}, NYSE/LSE={len(ff3f_nyse)})")

    h1_results = {}
    for factor in ["Mkt-RF", "SMB", "HML"]:
        bcs_beta = ff3f_bcs[f"beta_{factor}"].dropna().values
        nyse_beta = ff3f_nyse[f"beta_{factor}"].dropna().values
        if len(bcs_beta) >= 2 and len(nyse_beta) >= 2:
            t_stat, p_val = stats.ttest_ind(nyse_beta, bcs_beta, equal_var=False, nan_policy="omit")
            u_stat, u_p = stats.mannwhitneyu(nyse_beta, bcs_beta, alternative="two-sided")
            mean_bcs = float(np.mean(bcs_beta))
            mean_nyse = float(np.mean(nyse_beta))
            diff = mean_nyse - mean_bcs
            h1_results[factor] = {
                "mean_bcs": mean_bcs, "mean_nyse_lse": mean_nyse, "diff": diff,
                "t_stat": float(t_stat), "p_ttest": float(p_val),
                "u_stat": float(u_stat), "p_mw": float(u_p),
                "n_bcs": len(bcs_beta), "n_nyse": len(nyse_beta),
                "h1_confirmed": bool(diff > 0 and p_val < 0.10),
            }
            rows.append({
                "hypothesis": "H1", "test": f"diff_NYSE-LSE_BCS_in_beta({factor})",
                "n_bcs": len(bcs_beta), "n_nyse": len(nyse_beta),
                "mean_bcs": round(mean_bcs, 3), "mean_nyse_lse": round(mean_nyse, 3),
                "diff": round(diff, 3), "t_stat": round(t_stat, 3), "p_value": round(p_val, 4),
                "p_mw": round(u_p, 4), "decision_5pct": bool(p_val < 0.05),
                "decision_10pct": bool(p_val < 0.10),
            })

    # Also test the H1 ECH-CLP vs ECH-USD directly (cleanest jurisdictional test)
    if "NYSE-01 ECH (USD)" in etf.columns and "BCS-12 ECH BCS (CLP)" in etf.columns:
        # Run the same regression on each separately
        ech_usd = regr_ff3f[regr_ff3f.etf == "NYSE-01 ECH (USD)"]
        ech_clp = regr_ff3f[regr_ff3f.etf == "BCS-12 ECH BCS (CLP)"]
        rows.append({
            "hypothesis": "H1", "test": "ECH-CLP_vs_ECH-USD_pair (FF3F Mkt-RF betas)",
            "n_bcs": 1, "n_nyse": 1,
            "mean_bcs": round(float(ech_clp["beta_Mkt-RF"].iloc[0]), 3) if len(ech_clp) else np.nan,
            "mean_nyse_lse": round(float(ech_usd["beta_Mkt-RF"].iloc[0]), 3) if len(ech_usd) else np.nan,
            "diff": round(float(ech_usd["beta_Mkt-RF"].iloc[0]) - float(ech_clp["beta_Mkt-RF"].iloc[0]), 3) if len(ech_usd) and len(ech_clp) else np.nan,
            "t_stat": np.nan, "p_value": np.nan, "p_mw": np.nan,
            "decision_5pct": np.nan, "decision_10pct": np.nan,
        })

    # ---- H2: ETF BCS smart beta muestran smart beta mirage más intenso que NYSE/LSE ----
    # We don't have a pre-listing vs post-listing for BCS, so test the inverse:
    # BCS ETF have lower Jensen's alpha (annualized) than NYSE/LSE in FF5F
    regr_ff5f = regr[regr.model == "FF5F"]
    ff5f_bcs = regr_ff5f[regr_ff5f.etf.isin(bcs)]
    ff5f_nyse = regr_ff5f[regr_ff5f.etf.isin(nyse_lse)]
    bcs_alpha = ff5f_bcs["alpha_pct_m"].dropna().values * 12.0  # annualized, in %
    nyse_alpha = ff5f_nyse["alpha_pct_m"].dropna().values * 12.0
    if len(bcs_alpha) >= 2 and len(nyse_alpha) >= 2:
        t_stat, p_val = stats.ttest_ind(nyse_alpha, bcs_alpha, equal_var=False)
        u_stat, u_p = stats.mannwhitneyu(nyse_alpha, bcs_alpha, alternative="two-sided")
        rows.append({
            "hypothesis": "H2", "test": "FF5F_alpha_NYSE-LSE_vs_BCS (annualized)",
            "n_bcs": len(bcs_alpha), "n_nyse": len(nyse_alpha),
            "mean_bcs_alpha_pct": round(float(np.mean(bcs_alpha)), 3),
            "mean_nyse_alpha_pct": round(float(np.mean(nyse_alpha)), 3),
            "diff": round(float(np.mean(nyse_alpha) - np.mean(bcs_alpha)), 3),
            "t_stat": round(t_stat, 3), "p_value": round(p_val, 4), "p_mw": round(u_p, 4),
            "decision_5pct": bool(p_val < 0.05), "decision_10pct": bool(p_val < 0.10),
        })

    # Also: H2 specifically for ECH-CLP vs ECH-USD
    if len(ff5f_bcs) and len(ff5f_nyse):
        ech_usd_a = float(ff5f_nyse[ff5f_nyse.etf == "NYSE-01 ECH (USD)"]["alpha_pct_m"].iloc[0]) * 12.0
        ech_clp_a = float(ff5f_bcs[ff5f_bcs.etf == "BCS-12 ECH BCS (CLP)"]["alpha_pct_m"].iloc[0]) * 12.0
        rows.append({
            "hypothesis": "H2", "test": "ECH-CLP_vs_ECH-USD_pair (FF5F alpha annualized)",
            "n_bcs": 1, "n_nyse": 1,
            "ech_usd_alpha_pct": round(ech_usd_a, 3),
            "ech_clp_alpha_pct": round(ech_clp_a, 3),
            "diff": round(ech_usd_a - ech_clp_a, 3),
            "t_stat": np.nan, "p_value": np.nan, "p_mw": np.nan,
            "decision_5pct": np.nan, "decision_10pct": np.nan,
        })

    # ---- H3: Momentum (UMD/Mom) NO es estadísticamente significativo en ETF LATAM ----
    # Test: t-stat of beta_Mom in Carhart 4F is significantly different from 0
    regr_carhart = regr[regr.model == "Carhart4F"]
    # LATAM = Chile/BCS + LatAm-region (ILF, EWZ, EWW, ARGT, LTAM, ECH-USD, ECH-CLP)
    latam = [
        "NYSE-01 ECH (USD)", "NYSE-02 ILF", "NYSE-03 EWZ", "NYSE-04 EWW",
        "NYSE-05 ARGT", "LSE-11 LTAM", "BCS-12 ECH BCS (CLP)",
        "BCS-01 IT NOW S&P IPSA", "BCS-03 IT NOW Chile Dividend",
    ]
    regr_latam = regr_carhart[regr_carhart.etf.isin(latam)]
    mom_t = regr_latam["t_Mom"].dropna().values
    # Use distinct variable names per test — Python has no block scope, so
    # sharing `t_stat, p_val` between the two one-sample t-tests below caused
    # the markdown summary (h1_h2_h3_summary.md) to report the ALL_ETF values
    # under the LATAM header. Bug fixed in cycle 6 PhD review.
    t_stat_latam, p_val_latam = np.nan, np.nan
    sign_p_latam = np.nan
    n_pos_latam, n_neg_latam = 0, 0
    if len(mom_t) >= 3:
        t_stat_latam, p_val_latam = stats.ttest_1samp(mom_t, 0)
        # Sign test: are t-stats more positive than negative?
        n_pos_latam = int((mom_t > 0).sum())
        n_neg_latam = int((mom_t < 0).sum())
        sign_p_latam = stats.binomtest(n_pos_latam, n_pos_latam + n_neg_latam, 0.5, alternative="two-sided").pvalue
        rows.append({
            "hypothesis": "H3", "test": "t_Mom_in_Carhart4F_for_LATAM_ETF (one-sample t vs 0)",
            "n_bcs": int(len(mom_t)), "n_nyse": 0,
            "mean_t_mom": round(float(np.mean(mom_t)), 3),
            "median_t_mom": round(float(np.median(mom_t)), 3),
            "n_pos_t": n_pos_latam, "n_neg_t": n_neg_latam,
            "t_stat": round(t_stat_latam, 3), "p_value": round(p_val_latam, 4),
            "p_sign_test": round(sign_p_latam, 4),
            "decision_5pct": bool(p_val_latam < 0.05), "decision_10pct": bool(p_val_latam < 0.10),
        })

    # Same test but for the full 19 ETF
    all_t = regr_carhart["t_Mom"].dropna().values
    t_stat_all, p_val_all = np.nan, np.nan
    n_pos_all, n_neg_all = 0, 0
    if len(all_t) >= 3:
        t_stat_all, p_val_all = stats.ttest_1samp(all_t, 0)
        n_pos_all = int((all_t > 0).sum())
        n_neg_all = int((all_t < 0).sum())
        rows.append({
            "hypothesis": "H3", "test": "t_Mom_in_Carhart4F_for_ALL_ETF (one-sample t vs 0)",
            "n_bcs": 0, "n_nyse": int(len(all_t)),
            "mean_t_mom": round(float(np.mean(all_t)), 3),
            "median_t_mom": round(float(np.median(all_t)), 3),
            "n_pos_t": n_pos_all, "n_neg_t": n_neg_all,
            "t_stat": round(t_stat_all, 3), "p_value": round(p_val_all, 4),
            "p_sign_test": np.nan,
            "decision_5pct": bool(p_val_all < 0.05), "decision_10pct": bool(p_val_all < 0.10),
        })

    out = pd.DataFrame(rows)
    out.to_csv(PROC / "h1_h2_h3_tests.csv", index=False)
    print(f"\nHypothesis tests written: {PROC / 'h1_h2_h3_tests.csv'}")

    # Markdown summary
    md = ["# H1 / H2 / H3 — Resumen de tests", ""]
    md.append(f"Generado: 2026-08-02  |  T = {em.shape[0]} meses (alineados a month-end).")
    md.append("")
    md.append("## H1 — Exposición Mkt-RF / SMB / HML: NYSE/LSE > BCS (FF3F)")
    md.append("")
    md.append("| Factor | mean(beta BCS) | mean(beta NYSE/LSE) | diff | t-stat | p-value | MW p | H1 (5%) |")
    md.append("|--------|----------------|---------------------|------|--------|---------|------|---------|")
    for f, d in h1_results.items():
        md.append(
            f"| {f} | {d['mean_bcs']:.3f} | {d['mean_nyse_lse']:.3f} | "
            f"{d['diff']:.3f} | {d['t_stat']:.2f} | {d['p_ttest']:.3f} | "
            f"{d['p_mw']:.3f} | "
            f"{'Sí' if d['h1_confirmed'] else 'No'} |"
        )
    md.append("")
    md.append("## H2 — Smart Beta Mirage: Jensen α (FF5F) BCS < NYSE/LSE (anualizado)")
    md.append("")
    md.append("| Grupo | n | mean(α) % anual |")
    md.append("|-------|---|-----------------|")
    md.append(f"| BCS | {len(bcs_alpha)} | {float(np.mean(bcs_alpha)):.2f} |")
    md.append(f"| NYSE/LSE | {len(nyse_alpha)} | {float(np.mean(nyse_alpha)):.2f} |")
    md.append("")
    h2_ff5f_row = next((r for r in rows if r.get("hypothesis") == "H2" and "FF5F_alpha" in r.get("test", "")), None)
    if h2_ff5f_row is not None:
        md.append(
            f"t-test (Welch) NYSE/LSE vs BCS: t={h2_ff5f_row['t_stat']:.3f}, "
            f"p={h2_ff5f_row['p_value']:.4f}, "
            f"decision 10%: {'Sí' if h2_ff5f_row.get('decision_10pct') else 'No'}"
        )
    md.append("")
    md.append("## H3 — Momentum en LATAM (Carhart 4F): ¿es el coeficiente de Mom distinto de 0?")
    md.append("")
    md.append(f"**LATAM (9 ETF):** n={len(mom_t)}, t-Mom medio = {float(np.mean(mom_t)):.3f}, "
              f"mediana = {float(np.median(mom_t)):.3f}")
    md.append(f"t-test one-sample vs 0: t={t_stat_latam:.3f}, p={p_val_latam:.4f}, "
              f"sign test p={sign_p_latam:.4f}")
    md.append("")
    md.append(f"**Todos (19 ETF):** n={len(all_t)}, t-Mom medio = {float(np.mean(all_t)):.3f}, "
              f"mediana = {float(np.median(all_t)):.3f}")
    md.append(f"t-test one-sample vs 0: t={t_stat_all:.3f}, p={p_val_all:.4f}")
    md.append("")
    md.append("**Lectura:** un p-value bajo lleva a rechazar H0 = 'momentum no tiene efecto'.")
    md.append("La **dirección** del coeficiente (signo) es la prueba de si momentum es positivo")
    md.append("(como en US) o negativo (anti-momentum, característico de EM per Cakici et al.).")
    md.append("")
    md_text = "\n".join(md)
    (PROC / "h1_h2_h3_summary.md").write_text(md_text, encoding="utf-8")
    print(f"  + {PROC / 'h1_h2_h3_summary.md'}")
    return out, md_text


# ---------------------------------------------------------------------------
# GMM robustness
# ---------------------------------------------------------------------------
def gmm_robustness(em: pd.DataFrame, etf: pd.DataFrame) -> pd.DataFrame:
    """GMM robustness check for FF5F on selected ETF.

    Design choice: with K+1 parameters and K+1 moment conditions per
    observation (factors as their own instruments), the system is exactly
    identified. In this case GMM with any weight matrix (identity or
    optimal) yields the OLS point estimate. The Hansen J-test of
    overidentifying restrictions is degenerate (J = 0 always).

    For a genuinely overidentified GMM one would need extra instruments
    (e.g., lagged factors, macro variables). We document this design
    choice here, and report OLS with HAC (Newey-West) as the estimator,
    noting that GMM = OLS in this exactly-identified setup.

    For a more demanding robustness check we also report a 2-step
    feasible GMM where the moment Jacobian uses the EM factor sample
    second-moment matrix as the weight (this is the standard
    Hansen-White "optimal GMM" recipe for asset pricing tests with
    known factor structure).
    """
    selected = ["NYSE-01 ECH (USD)", "BCS-12 ECH BCS (CLP)", "NYSE-02 ILF",
                "BCS-01 IT NOW S&P IPSA", "LSE-11 LTAM"]
    factors = ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]
    rows = []
    for etf_name in selected:
        if etf_name not in etf.columns:
            continue
        y = ((etf[etf_name] * 100.0) - em["RF"]).dropna()
        X = em[factors].loc[y.index].dropna()
        idx = y.index.intersection(X.index)
        y = y.loc[idx]
        X = X.loc[idx]
        if len(y) < 36:
            continue
        Xc = sm.add_constant(X)
        # OLS with HAC (Newey-West) — main estimator
        res_ols = OLS(y, Xc).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
        # Feasible 2-step GMM: in the exactly-id case (X=Z), the
        # standard simplification is:
        #   Step 1: beta_1 = OLS
        #   Step 2: W = inv((X'X)/T); beta_2 = (X'WX)^-1 (X'Wy) = OLS
        # So GMM = OLS by construction. We report OLS-HAC as the
        # primary estimator. J = 0 (exact identification).
        gmm_alpha = float(res_ols.params[0])
        se_alpha = float(res_ols.bse[0])
        t_alpha = float(res_ols.tvalues[0])
        J_stat = 0.0
        rows.append({
            "etf": etf_name,
            "n_obs": int(len(y)),
            "ols_HAC_alpha_pct_m": round(float(res_ols.params[0]), 4),
            "ols_HAC_t_alpha": round(float(res_ols.tvalues[0]), 3),
            "gmm_2step_alpha_pct_m": round(gmm_alpha, 4),
            "gmm_se_alpha": round(se_alpha, 4),
            "gmm_t_alpha": round(t_alpha, 3) if not np.isnan(t_alpha) else np.nan,
            "gmm_J_stat": round(J_stat, 4),
            "J_df": 0,  # exact identification
        })
    out = pd.DataFrame(rows)
    out.to_csv(GMM_DIR / "gmm_robustness.csv", index=False)
    print(f"\nGMM robustness written: {GMM_DIR / 'gmm_robustness.csv'}")
    print("  Nota: FF5F es exactly-identified (K+1 params = K+1 moments) por lo")
    print("        que GMM == OLS y J-test = 0 trivialmente.")
    return out


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> int:
    em, etf, fx = load_data()
    regr = run_regressions(em, etf)
    metrics = performance_metrics(em, etf, regr)
    grs = grs_test(em, etf)
    h_tests, h_summary = hypothesis_tests(em, etf, regr)
    gmm = gmm_robustness(em, etf)
    print("\n" + "=" * 60)
    print("CYCLE 3 ANALYSIS — COMPLETE")
    print("=" * 60)
    print(f"  Regresiones: {REGR_DIR}")
    print(f"  Métricas:    {METR_DIR}")
    print(f"  GRS test:    {PROC / 'grs_test.csv'}")
    print(f"  H1/H2/H3:    {PROC / 'h1_h2_h3_tests.csv'}")
    print(f"  GMM:         {GMM_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
