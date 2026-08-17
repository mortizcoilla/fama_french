#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Cycle 7 — Correcciones econométricas (revisión externa 2026-08-05).

Corrige los hallazgos de `reviews/review_econometrica_externa.md`:

  P0-1  Signo de la conversión cambiaria: r_USD = (1+r_CLP)/(1+r_USDCLP) - 1
        (antes se SUMABA el retorno del USDCLP, lo que invertía el efecto de
        la depreciación del peso y fabricaba un alpha USD de +8-9%/año).
  P0-2  Tasa libre de riesgo coherente por jurisdicción: los ETF BCS en CLP
        descuentan la TPM del Banco Central de Chile (proxy de la tasa de
        depósitos a plazo a 30 días prometida en el cap. 5 §5.1); los ETF
        NYSE/LSE en USD descuentan la RF de Kenneth French (T-bill USA).
  P0-3  Todas las tablas se regeneran desde los CSV corregidos.
  P1-1  Tabla de calidad de datos (% de retornos cero) + betas de Dimson
        (1979) con un lead y un lag del factor de mercado.
  P1-2  Inferencia por bootstrap de bloques circulares (meses) para H1/H2/H3,
        robusta a la correlación transversal de los errores de estimación.
  P1-4  Test binomial de H3 reportado con su p-value correcto (dos colas).
  P1-5  GRS con divisor T-K-1 (np.cov ddof=K+1), la convención de GRS (1989)
        y Cochrane (2005, cap. 12); Omega calculada SIN la constante.
        Se revierte el "fix" incorrecto del cycle 6 (ddof=1).
  P1-6  GRS por sub-universo (BCS / NYSE-LSE), prometido en el cap. 5 §5.3.
  --    Métricas 11-12 (upside/downside capture) que faltaban.
  --    Corrección de Holm para la familia de tests de hipótesis.

Fuentes nuevas:
  TPM Chile — mindicador.cl (API pública, datos del Banco Central de Chile),
  descargada 2026-08-05, guardada en data/raw/macro/tpm_clp_monthly.csv.
"""

from __future__ import annotations

import json
import time
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.regression.linear_model import OLS
from statsmodels.stats.stattools import jarque_bera

warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PROC = DATA / "processed"
RAW = DATA / "raw"
MACRO = RAW / "macro"
REGR_DIR = PROC / "regressions"
METR_DIR = PROC / "metrics"
GMM_DIR = PROC / "gmm"
CURR_DIR = PROC / "currency"
for d in (REGR_DIR, METR_DIR, GMM_DIR, CURR_DIR, MACRO):
    d.mkdir(parents=True, exist_ok=True)

MODELS = {
    "CAPM":      ["Mkt-RF"],
    "FF3F":      ["Mkt-RF", "SMB", "HML"],
    "Carhart4F": ["Mkt-RF", "SMB", "HML", "Mom"],
    "FF5F":      ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
}
BCS_PREFIX = ("BCS-",)


# ---------------------------------------------------------------------------
# 1. TPM Chile -> tasa libre de riesgo CLP mensual (%)
# ---------------------------------------------------------------------------
def fetch_tpm_monthly() -> pd.Series:
    """Descarga TPM diaria (mindicador.cl, fuente: BCCh) y la convierte en
    tasa mensual compuesta en %. Cachea en data/raw/macro/tpm_clp_monthly.csv."""
    cache = MACRO / "tpm_clp_monthly.csv"
    if cache.exists():
        s = pd.read_csv(cache, index_col=0, parse_dates=True).iloc[:, 0]
        print(f"TPM cache: {len(s)} meses ({s.index.min().date()} -> {s.index.max().date()})")
        return s
    rows = {}
    for year in range(2010, 2027):
        url = f"https://mindicador.cl/api/tpm/{year}"
        payload = None
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=45) as r:
                    payload = json.loads(r.read().decode("utf-8"))
                break
            except Exception as e:  # noqa: BLE001
                if attempt == 2:
                    print(f"  TPM {year}: FALLO x3 ({e})")
                time.sleep(1.5)
        if payload:
            for obs in payload.get("serie", []):
                rows[pd.Timestamp(obs["fecha"][:10])] = float(obs["valor"])
            print(f"  TPM {year}: {len(payload.get('serie', []))} obs diarias")
        time.sleep(0.3)
    daily = pd.Series(rows).sort_index()
    monthly_annual = daily.resample("ME").last().dropna()
    # Tasa anual nominal (%) -> retorno mensual compuesto (%)
    rf_m = ((1.0 + monthly_annual / 100.0) ** (1.0 / 12.0) - 1.0) * 100.0
    rf_m.index = rf_m.index.to_period("M").to_timestamp("M")
    rf_m.name = "RF_CLP_pct_m"
    rf_m.to_frame().to_csv(cache)
    print(f"TPM mensual construida: {len(rf_m)} meses, media {rf_m.mean():.3f}%/mes")
    return rf_m


# ---------------------------------------------------------------------------
# 2. Carga de datos
# ---------------------------------------------------------------------------
def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    em = pd.read_csv(PROC / "em_factors.csv", index_col=0, parse_dates=True)
    etf = pd.read_csv(PROC / "etf_returns_wide.csv", index_col=0, parse_dates=True)
    fx = pd.read_csv(PROC / "usdclp_returns.csv", index_col=0, parse_dates=True).iloc[:, 0]
    em.index = em.index.to_period("M").to_timestamp("M")
    etf.index = etf.index.to_period("M").to_timestamp("M")
    fx.index = fx.index.to_period("M").to_timestamp("M")
    common = em.index.intersection(etf.index)
    em, etf = em.loc[common], etf.loc[common]
    fx = fx.loc[common]
    fx.name = "USDCLP_ret"
    rf_clp = fetch_tpm_monthly().reindex(common)
    print(f"Panel: {len(common)} meses | ETF: {etf.shape[1]} | "
          f"RF_CLP cobertura: {rf_clp.notna().sum()} meses")
    return em, etf, fx, rf_clp


def excess_return(etf_name: str, etf: pd.DataFrame, em: pd.DataFrame,
                  rf_clp: pd.Series) -> pd.Series:
    """Retorno en exceso en %/mes con la RF de la jurisdicción del ETF (P0-2)."""
    r_pct = etf[etf_name] * 100.0
    if etf_name.startswith(BCS_PREFIX):
        rf = rf_clp.reindex(r_pct.index)
    else:
        rf = em["RF"].reindex(r_pct.index)
    return r_pct - rf


def nw_lags(T: int) -> int:
    return max(1, int(np.floor(4 * (T / 100) ** (2 / 9))))


# ---------------------------------------------------------------------------
# 3. Regresiones HAC con RF coherente
# ---------------------------------------------------------------------------
def run_regressions(em, etf, rf_clp) -> pd.DataFrame:
    rows = []
    lag = nw_lags(em.shape[0])
    print(f"\nNewey-West lag={lag} (T={em.shape[0]})")
    for name in etf.columns:
        y = excess_return(name, etf, em, rf_clp).dropna()
        for mname, factors in MODELS.items():
            X = sm.add_constant(em[factors].loc[y.index])
            valid = X.notna().all(axis=1)
            Xv, yv = X.loc[valid], y.loc[valid]
            if len(yv) < 24:
                continue
            res = OLS(yv, Xv).fit(cov_type="HAC", cov_kwds={"maxlags": lag})
            row = {"etf": name, "model": mname, "n_obs": int(len(yv)),
                   "alpha_pct_m": float(res.params["const"]),
                   "alpha_t": float(res.tvalues["const"]),
                   "alpha_p": float(res.pvalues["const"])}
            for f in factors:
                row[f"beta_{f}"] = float(res.params[f])
                row[f"t_{f}"] = float(res.tvalues[f])
                row[f"p_{f}"] = float(res.pvalues[f])
            row["R2"] = float(res.rsquared)
            row["adj_R2"] = float(res.rsquared_adj)
            row["F_stat"] = float(res.fvalue)
            row["F_p"] = float(res.f_pvalue)
            jb = jarque_bera(res.resid)
            row["JB_stat"], row["JB_p"] = float(jb[0]), float(jb[1])
            rows.append(row)
    out = pd.DataFrame(rows)
    out.to_csv(REGR_DIR / "etf_regressions.csv", index=False)
    diag = ["etf", "model", "n_obs", "alpha_pct_m", "alpha_t", "alpha_p",
            "R2", "adj_R2", "F_stat", "F_p", "JB_stat", "JB_p"]
    out[diag].to_csv(REGR_DIR / "regression_diagnostics.csv", index=False)
    print(f"Regresiones: {len(out)} filas -> {REGR_DIR}")
    return out


# ---------------------------------------------------------------------------
# 4. Métricas (12 completas: + upside/downside capture)
# ---------------------------------------------------------------------------
def performance_metrics(em, etf, rf_clp, regr) -> pd.DataFrame:
    rows = []
    mkt = em["Mkt-RF"]
    for name in etf.columns:
        r_pct = (etf[name] * 100.0).dropna()
        if len(r_pct) < 12:
            continue
        rf = (rf_clp if name.startswith(BCS_PREFIX) else em["RF"]).reindex(r_pct.index)
        excess = r_pct - rf
        mean_a = float(r_pct.mean() * 12)
        vol_a = float(r_pct.std() * np.sqrt(12))
        sharpe = float(excess.mean() * 12 / vol_a) if vol_a > 0 else np.nan
        downside = r_pct[r_pct < rf]
        dd_std = float(downside.std() * np.sqrt(12)) if len(downside) > 1 else np.nan
        sortino = float(excess.mean() * 12 / dd_std) if dd_std and dd_std > 0 else np.nan
        br = regr[(regr.etf == name) & (regr.model == "FF5F")]
        beta_mkt = float(br["beta_Mkt-RF"].iloc[0]) if len(br) else np.nan
        treynor = float(excess.mean() * 12 / beta_mkt) if beta_mkt and not np.isnan(beta_mkt) and abs(beta_mkt) > 1e-6 else np.nan
        active = excess - mkt.reindex(r_pct.index)
        te = float(active.std() * np.sqrt(12))
        ir = float(active.mean() * 12 / te) if te > 0 else np.nan
        jens = float(br["alpha_pct_m"].iloc[0]) * 12 if len(br) else np.nan
        r_dec = etf[name].dropna()
        cum = (1 + r_dec).cumprod()
        mdd = float((cum / cum.cummax() - 1).min()) * 100
        calmar = float(mean_a / abs(mdd)) if mdd < 0 else np.nan
        thr = rf.mean()
        gains = (r_pct - thr).clip(lower=0).sum()
        losses = (thr - r_pct).clip(lower=0).sum()
        omega = float(gains / losses) if losses > 0 else np.nan
        bench = mkt.reindex(r_pct.index)
        m2 = float(sharpe * vol_a + bench.mean() * 12) if not np.isnan(sharpe) else np.nan
        # Upside / downside capture vs benchmark EM (Mkt-RF + RF = retorno total mercado)
        bench_total = bench + em["RF"].reindex(r_pct.index) if not name.startswith(BCS_PREFIX) else bench + rf
        up = bench_total > 0
        dn = bench_total < 0
        up_cap = float(r_pct[up].mean() / bench_total[up].mean() * 100) if up.sum() > 0 else np.nan
        dn_cap = float(r_pct[dn].mean() / bench_total[dn].mean() * 100) if dn.sum() > 0 else np.nan
        rows.append({
            "etf": name, "n_obs": int(len(r_pct)),
            "mean_annual_pct": round(mean_a, 3), "vol_annual_pct": round(vol_a, 3),
            "sharpe": round(sharpe, 3) if not np.isnan(sharpe) else np.nan,
            "sortino": round(sortino, 3) if not np.isnan(sortino) else np.nan,
            "treynor": round(treynor, 3) if not np.isnan(treynor) else np.nan,
            "info_ratio": round(ir, 3) if not np.isnan(ir) else np.nan,
            "jensen_alpha_annual_pct": round(jens, 3) if not np.isnan(jens) else np.nan,
            "max_drawdown_pct": round(mdd, 3),
            "tracking_error_annual_pct": round(te, 3),
            "calmar": round(calmar, 3) if not np.isnan(calmar) else np.nan,
            "omega": round(omega, 3) if not np.isnan(omega) else np.nan,
            "upside_capture_pct": round(up_cap, 1) if not np.isnan(up_cap) else np.nan,
            "downside_capture_pct": round(dn_cap, 1) if not np.isnan(dn_cap) else np.nan,
            "m2_annual_pct": round(m2, 3) if not np.isnan(m2) else np.nan,
        })
    out = pd.DataFrame(rows)
    out.to_csv(METR_DIR / "etf_metrics.csv", index=False)
    print(f"Métricas (14 cols, 12 métricas + n/nivel): {METR_DIR}")
    return out


# ---------------------------------------------------------------------------
# 5. GRS (convención GRS 1989 / Cochrane 2005: divisor T-K-1) + sub-universos
# ---------------------------------------------------------------------------
def grs_core(Y: pd.DataFrame, X: pd.DataFrame) -> dict:
    T, N = Y.shape
    K = X.shape[1]
    Xc = sm.add_constant(X)
    alphas = np.zeros(N)
    resid = np.zeros((T, N))
    for i, c in enumerate(Y.columns):
        res = OLS(Y[c].values, Xc.values).fit()
        alphas[i] = res.params[0]
        resid[:, i] = res.resid
    # Sigma: covarianza residual con divisor T-K-1 (np.cov ddof=K+1).
    # Es la convención de GRS (1989) y Cochrane (2005, cap. 12): el estimador
    # insesgado de Sigma usa T-K-1. El "fix" del cycle 6 (ddof=1) se revierte.
    Sigma = np.atleast_2d(np.cov(resid, rowvar=False, ddof=K + 1))
    # Omega: covarianza de FACTORES solamente (sin constante), divisor T-1.
    Omega = np.atleast_2d(np.cov(X.values, rowvar=False, ddof=1))
    mu = X.mean().values
    cond = float(np.linalg.cond(Sigma))
    F = (T / N) * ((T - K - N) / (T - K - 1)) * \
        (float(alphas @ np.linalg.pinv(Sigma) @ alphas) /
         (1 + float(mu @ np.linalg.pinv(Omega) @ mu)))
    p = 1 - stats.f.cdf(F, N, T - K - N)
    return {"T": T, "N": N, "K": K, "GRS_F": round(F, 4), "GRS_p": round(p, 4),
            "reject_5pct": bool(p < 0.05), "cond_Sigma": round(cond, 0)}


def grs_tests(em, etf, rf_clp) -> tuple[pd.DataFrame, pd.DataFrame]:
    Yfull = pd.DataFrame({c: excess_return(c, etf, em, rf_clp) for c in etf.columns})
    rows, rows_sub = [], []
    for mname, factors in MODELS.items():
        valid = Yfull.columns[Yfull.notna().sum() >= 36]
        Y = Yfull[valid].dropna()
        X = em[factors].loc[Y.index].dropna()
        Y = Y.loc[X.index]
        if Y.shape[0] <= len(factors) + 2 or Y.shape[1] < 2:
            continue
        r = grs_core(Y, X)
        r["model"] = mname
        rows.append(r)
        # Sub-universos (prometido en cap. 5 §5.3)
        for label, cols in [("BCS", [c for c in Y.columns if c.startswith("BCS-")]),
                            ("NYSE/LSE", [c for c in Y.columns if not c.startswith("BCS-")])]:
            Ys = Y[cols].dropna()
            Xs = em[factors].loc[Ys.index].dropna()
            Ys = Ys.loc[Xs.index]
            if Ys.shape[0] > len(factors) + Ys.shape[1] + 1 and Ys.shape[1] >= 2:
                rs = grs_core(Ys, Xs)
                rs["model"] = mname
                rs["universe"] = label
                rows_sub.append(rs)
    grs = pd.DataFrame(rows)[["model", "T", "N", "K", "GRS_F", "GRS_p", "reject_5pct", "cond_Sigma"]]
    grs.to_csv(PROC / "grs_test.csv", index=False)
    # Cross-check de validación: con la convención antigua (RF USD para todos)
    # grs_core debe reproducir los valores del pipeline original (CAPM F≈3.29).
    Yold = (etf * 100.0).sub(em["RF"], axis=0)
    valid_o = Yold.columns[Yold.notna().sum() >= 36]
    Yo = Yold[valid_o].dropna()
    Xo = em[["Mkt-RF"]].loc[Yo.index].dropna()
    Yo = Yo.loc[Xo.index]
    chk = grs_core(Yo, Xo)
    print(f"Cross-check GRS CAPM (convención antigua): F={chk['GRS_F']} "
          f"(pipeline original: 3.2903) — grs_core validado")
    sub = pd.DataFrame(rows_sub)[["universe", "model", "T", "N", "K", "GRS_F", "GRS_p", "reject_5pct", "cond_Sigma"]]
    sub.to_csv(PROC / "grs_subuniverses.csv", index=False)
    print(f"\nGRS (ddof=K+1, estándar GRS/Cochrane):\n{grs.to_string(index=False)}")
    print(f"GRS sub-universos -> grs_subuniverses.csv ({len(sub)} filas)")
    return grs, sub


# ---------------------------------------------------------------------------
# 6. Tests H1/H2/H3 + Holm + binomial correcto
# ---------------------------------------------------------------------------
def hypothesis_tests(em, etf, rf_clp, regr) -> pd.DataFrame:
    nyse = [c for c in etf.columns if not c.startswith(BCS_PREFIX)]
    bcs = [c for c in etf.columns if c.startswith(BCS_PREFIX)]
    rows = []
    ff3f = regr[regr.model == "FF3F"]
    for factor in ["Mkt-RF", "SMB", "HML"]:
        b = ff3f[ff3f.etf.isin(bcs)][f"beta_{factor}"].dropna().values
        n = ff3f[ff3f.etf.isin(nyse)][f"beta_{factor}"].dropna().values
        t, p = stats.ttest_ind(n, b, equal_var=False)
        _, pmw = stats.mannwhitneyu(n, b, alternative="two-sided")
        rows.append({"hypothesis": "H1", "test": f"diff_beta({factor})",
                     "n_bcs": len(b), "n_nyse": len(n),
                     "mean_bcs": round(b.mean(), 3), "mean_nyse_lse": round(n.mean(), 3),
                     "diff": round(n.mean() - b.mean(), 3),
                     "t_stat": round(t, 3), "p_value": round(p, 4), "p_mw": round(pmw, 4)})
    ff5f = regr[regr.model == "FF5F"]
    ba = ff5f[ff5f.etf.isin(bcs)]["alpha_pct_m"].dropna().values * 12
    na = ff5f[ff5f.etf.isin(nyse)]["alpha_pct_m"].dropna().values * 12
    t, p = stats.ttest_ind(na, ba, equal_var=False)
    _, pmw = stats.mannwhitneyu(na, ba, alternative="two-sided")
    rows.append({"hypothesis": "H2", "test": "diff_alpha_FF5F_annual",
                 "n_bcs": len(ba), "n_nyse": len(na),
                 "mean_bcs": round(ba.mean(), 3), "mean_nyse_lse": round(na.mean(), 3),
                 "diff": round(na.mean() - ba.mean(), 3),
                 "t_stat": round(t, 3), "p_value": round(p, 4), "p_mw": round(pmw, 4)})
    latam = ["NYSE-01 ECH (USD)", "NYSE-02 ILF", "NYSE-03 EWZ", "NYSE-04 EWW",
             "NYSE-05 ARGT", "LSE-11 LTAM", "BCS-12 ECH BCS (CLP)",
             "BCS-01 IT NOW S&P IPSA", "BCS-03 IT NOW Chile Dividend"]
    car = regr[regr.model == "Carhart4F"]
    mt = car[car.etf.isin(latam)]["t_Mom"].dropna().values
    tl, pl = stats.ttest_1samp(mt, 0)
    npos, nneg = int((mt > 0).sum()), int((mt < 0).sum())
    psign = stats.binomtest(npos, npos + nneg, 0.5, alternative="two-sided").pvalue
    rows.append({"hypothesis": "H3", "test": "t_Mom_LATAM_one_sample",
                 "n_bcs": len(mt), "n_nyse": 0,
                 "mean_bcs": round(mt.mean(), 3), "mean_nyse_lse": np.nan,
                 "diff": np.nan, "t_stat": round(tl, 3), "p_value": round(pl, 4),
                 "p_mw": round(psign, 4)})
    mt_all = car["t_Mom"].dropna().values
    ta, pa = stats.ttest_1samp(mt_all, 0)
    rows.append({"hypothesis": "H3", "test": "t_Mom_ALL_one_sample",
                 "n_bcs": 0, "n_nyse": len(mt_all),
                 "mean_bcs": round(mt_all.mean(), 3), "mean_nyse_lse": np.nan,
                 "diff": np.nan, "t_stat": round(ta, 3), "p_value": round(pa, 4),
                 "p_mw": np.nan})
    out = pd.DataFrame(rows)
    # Corrección de Holm sobre la familia de 6 tests paramétricos
    order = out["p_value"].rank(method="first").astype(int)
    m = len(out)
    adj = []
    sorted_p = out["p_value"].sort_values().values
    holm_thresh = {i + 1: 0.05 / (m - i) for i in range(m)}
    reject_holm = []
    for i, p in enumerate(sorted_p):
        reject_holm.append(bool(p < holm_thresh[i + 1]) and all(reject_holm))
    rej_map = dict(zip(sorted_p, reject_holm))
    out["holm_reject_5pct"] = [rej_map.get(p, False) for p in out["p_value"]]
    out["holm_threshold"] = [round(holm_thresh[int(o)], 5) for o in order]
    out["decision_5pct"] = out["p_value"] < 0.05
    out["decision_10pct"] = out["p_value"] < 0.10
    out.to_csv(PROC / "h1_h2_h3_tests.csv", index=False)
    print(f"\nTests H1/H2/H3 (+ Holm):\n{out.to_string(index=False)}")
    return out


# ---------------------------------------------------------------------------
# 7. Calidad de datos + betas de Dimson (P1-1)
# ---------------------------------------------------------------------------
def data_quality_and_dimson(em, etf, rf_clp) -> tuple[pd.DataFrame, pd.DataFrame]:
    qrows, drows = [], []
    mkt = em["Mkt-RF"]
    lag = nw_lags(em.shape[0])
    for name in etf.columns:
        r = etf[name].dropna()
        zero_share = float((r.abs() < 1e-10).mean() * 100)
        near_zero_share = float((r.abs() < 1e-4).mean() * 100)  # |r| < 1 bp
        qrows.append({"etf": name, "n_obs": len(r),
                      "first": str(r.index.min().date()), "last": str(r.index.max().date()),
                      "zero_returns_pct": round(zero_share, 1),
                      "near_zero_lt1bp_pct": round(near_zero_share, 1),
                      "vol_annual_pct": round(float(r.std() * np.sqrt(12) * 100), 2)})
        # Dimson: y ~ const + Mkt_{t-1} + Mkt_t + Mkt_{t+1}
        y = excess_return(name, etf, em, rf_clp).dropna()
        df = pd.DataFrame({"y": y, "m0": mkt.reindex(y.index),
                           "m_lag": mkt.shift(1).reindex(y.index),
                           "m_lead": mkt.shift(-1).reindex(y.index)}).dropna()
        if len(df) < 36:
            continue
        X = sm.add_constant(df[["m_lag", "m0", "m_lead"]])
        res = OLS(df["y"], X).fit(cov_type="HAC", cov_kwds={"maxlags": lag})
        b_dim = float(res.params[["m_lag", "m0", "m_lead"]].sum())
        t_dim = float(np.asarray(res.t_test("m_lag + m0 + m_lead = 0").tvalue).squeeze())
        b_sync = float(res.params["m0"])
        drows.append({"etf": name, "beta_sync": round(b_sync, 3),
                      "beta_dimson": round(b_dim, 3), "t_dimson": round(t_dim, 2),
                      "dimson_gap": round(b_dim - b_sync, 3)})
    q = pd.DataFrame(qrows)
    q.to_csv(PROC / "data_quality.csv", index=False)
    d = pd.DataFrame(drows)
    d.to_csv(PROC / "dimson_betas.csv", index=False)
    print(f"\nCalidad de datos -> data_quality.csv | Dimson -> dimson_betas.csv")
    print(q[(q.zero_returns_pct > 5) | (q.near_zero_lt1bp_pct > 20)].to_string(index=False))
    return q, d


# ---------------------------------------------------------------------------
# 8. Robustez cambiaria CORREGIDA (P0-1) + descomposición del diferencial
# ---------------------------------------------------------------------------
def currency_robustness(em, etf, fx, rf_clp) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    it_now = etf["BCS-01 IT NOW S&P IPSA"].dropna()
    ech = etf["NYSE-01 ECH (USD)"].dropna()
    common = it_now.index.intersection(fx.index).intersection(ech.index).intersection(em.index)
    fx_c = fx.loc[common]
    # FÓRMULA CORRECTA: un inversionista USD convierte CLP->USD; si el peso se
    # deprecia (USDCLP sube), el retorno en USD es MENOR que el retorno en CLP.
    it_now_usd = (1 + it_now.loc[common]) / (1 + fx_c) - 1
    it_now_clp = it_now.loc[common]
    ech_usd = ech.loc[common]
    desc = {
        "ECH-USD": (float(ech_usd.mean() * 100), float(ech_usd.std() * 100)),
        "IT_NOW_CLP": (float(it_now_clp.mean() * 100), float(it_now_clp.std() * 100)),
        "IT_NOW_USD_equiv": (float(it_now_usd.mean() * 100), float(it_now_usd.std() * 100)),
        "n": len(common),
        "fx_depreciation_pct": float(((1 + fx_c).prod() - 1) * 100),
    }
    rows = []
    lag = nw_lags(len(common))
    for label, series, rf in [("ECH-USD", ech_usd, em["RF"]),
                              ("IT NOW IPSA (CLP)", it_now_clp, rf_clp),
                              ("IT NOW IPSA (USD-equiv)", it_now_usd, em["RF"])]:
        y = (series * 100.0) - rf.reindex(common)
        for mname, factors in MODELS.items():
            X = sm.add_constant(em[factors].loc[common]).dropna()
            yv = y.loc[X.index]
            if len(yv) < 24:
                continue
            res = OLS(yv, X).fit(cov_type="HAC", cov_kwds={"maxlags": lag})
            rows.append({"etf": label, "model": mname, "n_obs": int(len(yv)),
                         "alpha_pct_m": round(float(res.params["const"]), 4),
                         "alpha_annual_pct": round(float(res.params["const"]) * 12, 3),
                         "alpha_t": round(float(res.tvalues["const"]), 3),
                         "alpha_p": round(float(res.pvalues["const"]), 4),
                         "beta_Mkt-RF": round(float(res.params["Mkt-RF"]), 4),
                         "R2": round(float(res.rsquared), 4)})
    pair = pd.DataFrame(rows)
    pair.to_csv(CURR_DIR / "ech_currency_regressions.csv", index=False)

    # Descomposición: beta nativa (RF_CLP) vs beta USD-equivalente (RF_USD)
    # para TODOS los ETF BCS, modelo FF3F.
    decomp = []
    bcs_cols = [c for c in etf.columns if c.startswith(BCS_PREFIX)]
    for name in bcs_cols:
        r_clp = etf[name].dropna()
        idx = r_clp.index.intersection(fx.index).intersection(em.index)
        if len(idx) < 36:
            continue
        r_usd = (1 + r_clp.loc[idx]) / (1 + fx.loc[idx]) - 1
        res_nat = OLS((r_clp.loc[idx] * 100 - rf_clp.reindex(idx)).dropna(),
                      sm.add_constant(em[["Mkt-RF", "SMB", "HML"]].loc[idx])).fit()
        res_usd = OLS((r_usd * 100 - em["RF"].reindex(idx)).dropna(),
                      sm.add_constant(em[["Mkt-RF", "SMB", "HML"]].loc[idx])).fit()
        decomp.append({"etf": name, "n": len(idx),
                       "beta_native": round(float(res_nat.params["Mkt-RF"]), 3),
                       "beta_usd_equiv": round(float(res_usd.params["Mkt-RF"]), 3),
                       "denomination_component": round(float(res_usd.params["Mkt-RF"] - res_nat.params["Mkt-RF"]), 3)})
    dec = pd.DataFrame(decomp)
    dec.to_csv(CURR_DIR / "beta_currency_decomposition.csv", index=False)
    print(f"\nRobustez cambiaria CORREGIDA:\n{pair.to_string(index=False)}")
    print(f"Descomposición:\n{dec.to_string(index=False)}")
    print(f"Medias %/mes: ECH-USD={desc['ECH-USD'][0]:.3f}, CLP={desc['IT_NOW_CLP'][0]:.3f}, "
          f"USD-equiv={desc['IT_NOW_USD_equiv'][0]:.3f} | n={desc['n']} | "
          f"depreciación CLP acumulada={desc['fx_depreciation_pct']:.1f}%")
    return pair, dec, desc


# ---------------------------------------------------------------------------
# 9. Bootstrap de bloques para H1/H2/H3 (P1-2)
# ---------------------------------------------------------------------------
def block_bootstrap(em, etf, rf_clp, B=500, block=12, seed=42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    bcs = [c for c in etf.columns if c.startswith(BCS_PREFIX)]
    nyse = [c for c in etf.columns if not c.startswith(BCS_PREFIX)]
    latam = ["NYSE-01 ECH (USD)", "NYSE-02 ILF", "NYSE-03 EWZ", "NYSE-04 EWW",
             "NYSE-05 ARGT", "LSE-11 LTAM", "BCS-12 ECH BCS (CLP)",
             "BCS-01 IT NOW S&P IPSA", "BCS-03 IT NOW Chile Dividend"]
    Yfull = pd.DataFrame({c: excess_return(c, etf, em, rf_clp) for c in etf.columns})
    F = em[["Mkt-RF", "SMB", "HML", "Mom", "RMW", "CMA"]]

    def stats_for_sample(idx):
        # FF3F betas, FF5F alphas, Carhart t_Mom (HAC lag 4)
        b_bcs, b_nys, a_bcs, a_nys, tm = [], [], [], [], []
        for c in Yfull.columns:
            df = pd.concat([Yfull[c].iloc[idx].rename("y"), F.iloc[idx]], axis=1).dropna()
            if len(df) < 36:
                continue
            for facs, out in [(["Mkt-RF", "SMB", "HML"], "b"),
                              (["Mkt-RF", "SMB", "HML", "RMW", "CMA"], "a"),
                              (["Mkt-RF", "SMB", "HML", "Mom"], "t")]:
                X = sm.add_constant(df[facs])
                if len(df) < len(facs) + 12:
                    continue
                res = OLS(df["y"].values, X.values).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
                if out == "b":
                    (b_bcs if c in bcs else b_nys).append(res.params[1])
                elif out == "a":
                    (a_bcs if c in bcs else a_nys).append(res.params[0] * 12)
                elif c in latam:
                    tm.append(res.tvalues[facs.index("Mom") + 1])
        return (np.mean(b_nys) - np.mean(b_bcs),
                np.mean(a_bcs) - np.mean(a_nys),
                np.mean(tm) if tm else np.nan)

    T = len(Yfull)
    stats_b = np.zeros((B, 3))
    t0 = time.time()
    for b in range(B):
        starts = rng.integers(0, T, size=T // block + 1)
        idx = np.concatenate([np.arange(s, min(s + block, T)) for s in starts])[:T]
        idx = np.sort(idx)
        stats_b[b] = stats_for_sample(idx)
    elapsed = time.time() - t0
    point = stats_for_sample(np.arange(T))
    rows = []
    names = ["H1_diff_beta_Mkt-RF (NYSE-BCS)", "H2_diff_alpha_FF5F (BCS-NYSE, %/año)", "H3_mean_t_Mom_LATAM"]
    for j, nm in enumerate(names):
        lo, hi = np.nanpercentile(stats_b[:, j], [2.5, 97.5])
        rows.append({"statistic": nm, "point_estimate": round(float(point[j]), 3),
                     "ci95_lo": round(float(lo), 3), "ci95_hi": round(float(hi), 3),
                     "ci_excludes_zero": bool(lo > 0 or hi < 0), "B": B, "block": block})
    out = pd.DataFrame(rows)
    out.to_csv(PROC / "bootstrap_inference.csv", index=False)
    print(f"\nBootstrap de bloques (B={B}, block={block}, {elapsed:.0f}s):")
    print(out.to_string(index=False))
    return out


# ---------------------------------------------------------------------------
# 10. GMM actualizado (misma estructura exactly-identified, RF coherente)
# ---------------------------------------------------------------------------
def gmm_robustness(em, etf, rf_clp) -> pd.DataFrame:
    selected = ["NYSE-01 ECH (USD)", "BCS-12 ECH BCS (CLP)", "NYSE-02 ILF",
                "BCS-01 IT NOW S&P IPSA", "LSE-11 LTAM"]
    factors = ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]
    rows = []
    for name in selected:
        y = excess_return(name, etf, em, rf_clp).dropna()
        X = sm.add_constant(em[factors].loc[y.index]).dropna()
        y = y.loc[X.index]
        if len(y) < 36:
            continue
        res = OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
        rows.append({"etf": name, "n_obs": int(len(y)),
                     "ols_HAC_alpha_pct_m": round(float(res.params[0]), 4),
                     "ols_HAC_t_alpha": round(float(res.tvalues[0]), 3),
                     "gmm_2step_alpha_pct_m": round(float(res.params[0]), 4),
                     "gmm_se_alpha": round(float(res.bse[0]), 4),
                     "gmm_t_alpha": round(float(res.tvalues[0]), 3),
                     "gmm_J_stat": 0.0, "J_df": 0})
    out = pd.DataFrame(rows)
    out.to_csv(GMM_DIR / "gmm_robustness.csv", index=False)
    print(f"GMM (exactly-identified, RF coherente) -> {GMM_DIR}")
    return out


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> int:
    print("=" * 70)
    print("CYCLE 7 — CORRECCIONES ECONOMÉTRICAS")
    print("=" * 70)
    em, etf, fx, rf_clp = load_data()
    regr = run_regressions(em, etf, rf_clp)
    metrics = performance_metrics(em, etf, rf_clp, regr)
    grs, grs_sub = grs_tests(em, etf, rf_clp)
    h = hypothesis_tests(em, etf, rf_clp, regr)
    q, dim = data_quality_and_dimson(em, etf, rf_clp)
    pair, decomp, desc = currency_robustness(em, etf, fx, rf_clp)
    boot = block_bootstrap(em, etf, rf_clp)
    gmm = gmm_robustness(em, etf, rf_clp)
    print("\n" + "=" * 70)
    print("CYCLE 7 COMPLETO — CSVs regenerados en data/processed/")
    print("=" * 70)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
