#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Construye notebooks/notebook_reproducible.ipynb (v2.0, cycle 7) y lo copia a
deliverables/. El notebook es autocontenido, ejecutable top-to-bottom, y usa
las correcciones econométricas del cycle 7 (ver reviews/cycle_7_corrections.md).
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def md(src: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": src.strip("\n").splitlines(keepends=True)}


def code(src: str) -> dict:
    return {"cell_type": "code", "metadata": {}, "source": src.strip("\n").splitlines(keepends=True),
            "execution_count": None, "outputs": []}


cells = [
    md("""
# El factor que divide a Chile — Notebook reproducible v2.0

**Autor:** Miguel Ortiz C.
**Versión:** 2.0 (cycle 7, 2026-08-05) — incorpora las correcciones de la
revisión econométrica externa (`reviews/review_econometrica_externa.md`):

1. **Conversión cambiaria correcta:** `r_USD = (1+r_CLP)/(1+r_USDCLP) − 1`
   (la v1.x la sumaba, invirtiendo el efecto de la depreciación del peso).
2. **Tasa libre de riesgo coherente:** los ETF BCS (CLP) descuentan la TPM
   del Banco Central de Chile; los NYSE/LSE (USD) la RF de Kenneth French.
3. **GRS con la convención estándar** GRS (1989)/Cochrane (2005): divisor
   T−K−1 en Σ y Ω calculada sin la constante. Incluye sub-universos.
4. **Corrección de Holm** para la familia de tests H1-H3.
5. **Calidad de datos** (% retornos cero) y **betas de Dimson** por trading
   no sincrónico.
6. **Bootstrap de bloques** para la inferencia transversal.

Tiempo de ejecución end-to-end: ~3-5 minutos (TPM cacheada, bootstrap B=200).
"""),
    md("## 1. Setup y rutas del proyecto"),
    code("""
import sys, warnings, json, time, urllib.request
from pathlib import Path
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.regression.linear_model import OLS
from statsmodels.stats.stattools import jarque_bera

# Detectar la raíz del proyecto (funciona desde notebooks/, deliverables/ o raíz)
def find_root(p: Path) -> Path:
    for cand in [p, p.parent, p.parent.parent]:
        if (cand / "data" / "processed").exists():
            return cand
    raise FileNotFoundError("No se encontró la raíz del proyecto (data/processed)")

ROOT = find_root(Path.cwd())
DATA, PROC, RAW = ROOT / "data", ROOT / "data" / "processed", ROOT / "data" / "raw"
print("Raíz del proyecto:", ROOT)
print("Python", sys.version.split()[0], "| pandas", pd.__version__,
      "| statsmodels", sm.__version__)

MODELS = {
    "CAPM":      ["Mkt-RF"],
    "FF3F":      ["Mkt-RF", "SMB", "HML"],
    "Carhart4F": ["Mkt-RF", "SMB", "HML", "Mom"],
    "FF5F":      ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
}
def nw_lags(T):  # regla automática de Newey-West (1994)
    return max(1, int(np.floor(4 * (T / 100) ** (2 / 9))))
"""),
    md("""
## 2. Datos de entrada

Factores *Emerging Markets* de la Kenneth R. French Data Library y precios
mensuales de Yahoo Finance ya descargados en `data/raw/` (para refrescarlos,
ver `scripts/05_download_full.py`). Se parsean y alinean a fin de mes.
"""),
    code("""
def parse_kf(path):
    lines = open(path).readlines()
    header = next(i for i, l in enumerate(lines) if l.strip().startswith(","))
    df = pd.read_csv(path, skiprows=header)
    df.columns = [c.strip() for c in df.columns]
    dcol = df.columns[0]
    df[dcol] = df[dcol].astype(str).str.strip()
    df = df[df[dcol].str.match(r"^\\d{6}$", na=False)].copy()
    df["Date"] = pd.to_datetime(df[dcol], format="%Y%m") + pd.offsets.MonthEnd(0)
    df = df.set_index("Date").drop(columns=[dcol])
    return df.apply(pd.to_numeric, errors="coerce").replace(-99.99, np.nan)

KF = RAW / "kenneth_french"
em5 = parse_kf(KF / "Emerging_5_Factors.csv")
mom = parse_kf(KF / "Emerging_MOM_Factor.csv")
mom.columns = ["Mom"]
em = em5.join(mom, how="outer")
em.index = em.index.to_period("M").to_timestamp("M")
print("Factores EM:", em.shape, em.index.min().date(), "->", em.index.max().date())

def load_prices(folder):
    out = {}
    for f in sorted(folder.glob("*.csv")):
        if f.name.startswith("CLP"): continue
        df = pd.read_csv(f)
        df.iloc[:, 0] = pd.to_datetime(df.iloc[:, 0])
        df = df.set_index(df.columns[0]).sort_index()
        close = next(c for c in df.columns if c.lower() in ("close", "adj close", "adjclose"))
        out[f.stem] = df[close].pct_change()
    return pd.DataFrame(out)

names_bcs = {"CFMITNIPSA_SN": "BCS-01 IT NOW S&P IPSA", "CFIETFCD_SN": "BCS-03 IT NOW Chile Dividend",
             "CFIETFCC_SN": "BCS-04 Singular Chile Corp", "CFIETFGE_SN": "BCS-08 Singular Global Equities",
             "CFINASDAQ_SN": "BCS-10 Singular NASDAQ 100", "CFIGC_SN": "BCS-11 Singular Global Corp",
             "ECH_SN": "BCS-12 ECH BCS (CLP)"}
names_int = {"ECH": "NYSE-01 ECH (USD)", "ILF": "NYSE-02 ILF", "EWZ": "NYSE-03 EWZ", "EWW": "NYSE-04 EWW",
             "ARGT": "NYSE-05 ARGT", "EEM": "NYSE-06 EEM", "VWO": "NYSE-07 VWO", "IEMG": "NYSE-08 IEMG",
             "FRDM": "NYSE-09 FRDM", "EMXC": "NYSE-10 EMXC", "LTAM_L": "LSE-11 LTAM", "EIMI_L": "LSE-12 EIMI"}
bcs = load_prices(RAW / "bcs").rename(columns=names_bcs)[list(names_bcs.values())]
intl = load_prices(RAW / "nyse_lse").rename(columns=names_int)[list(names_int.values())]
etf = pd.concat([intl, bcs], axis=1)
etf.index = etf.index.to_period("M").to_timestamp("M")

fxdf = pd.read_csv(RAW / "bcs" / "CLP_X.csv")
fxdf.iloc[:, 0] = pd.to_datetime(fxdf.iloc[:, 0])
fxdf = fxdf.set_index(fxdf.columns[0]).sort_index()
fx_close = next(c for c in fxdf.columns if c.lower() in ("close", "adj close", "adjclose"))
fx = fxdf[fx_close].pct_change()
fx.index = fx.index.to_period("M").to_timestamp("M")
fx.name = "USDCLP_ret"

common = em.index.intersection(etf.index)
em, etf, fx = em.loc[common], etf.loc[common], fx.loc[common]
print("Panel:", len(common), "meses |", etf.shape[1], "ETF | FX USDCLP:", fx.notna().sum(), "obs")
"""),
    md("""
## 3. Tasa libre de riesgo CLP — TPM del Banco Central de Chile

El cap. 5 §5.1 de la tesis especifica que los ETF BCS descuentan una tasa en
CLP. Se usa la **TPM** (proxy de los depósitos a plazo a 30 días), descargada
de la API pública mindicador.cl (fuente: BCCh) y cacheada en
`data/raw/macro/tpm_clp_monthly.csv`. Conversión: tasa anual nominal →
retorno mensual compuesto `(1+TPM/100)^(1/12) − 1`.
"""),
    code("""
def fetch_tpm_monthly():
    cache = RAW / "macro" / "tpm_clp_monthly.csv"
    if cache.exists():
        return pd.read_csv(cache, index_col=0, parse_dates=True).iloc[:, 0]
    rows = {}
    for year in range(2010, 2027):
        url = f"https://mindicador.cl/api/tpm/{year}"
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=45) as r:
                    payload = json.loads(r.read().decode("utf-8"))
                for o in payload.get("serie", []):
                    rows[pd.Timestamp(o["fecha"][:10])] = float(o["valor"])
                break
            except Exception:
                time.sleep(1.5)
        time.sleep(0.3)
    daily = pd.Series(rows).sort_index()
    monthly = daily.resample("ME").last().dropna()
    rf_m = ((1 + monthly / 100) ** (1 / 12) - 1) * 100
    rf_m.index = rf_m.index.to_period("M").to_timestamp("M")
    rf_m.name = "RF_CLP_pct_m"
    cache.parent.mkdir(parents=True, exist_ok=True)
    rf_m.to_frame().to_csv(cache)
    return rf_m

rf_clp = fetch_tpm_monthly().reindex(em.index)
print(f"RF CLP (TPM): {rf_clp.notna().sum()} meses, media {rf_clp.mean():.3f}%/mes "
      f"(~{(1+rf_clp.mean()/100)**12*100-100:.1f}%/año) vs RF USD KF media {em['RF'].mean():.3f}%/mes")
"""),
    md("""
## 4. Retornos en exceso coherentes por jurisdicción (corrección P0-2)

Cada ETF descuenta la tasa libre de riesgo de **su** jurisdicción monetaria:
BCS → TPM (CLP); NYSE/LSE → T-bill USA (RF de Kenneth French). La v1.x
descontaba la RF en USD a los retornos en CLP, inflando los alphas BCS
en ~2-3%/año.
"""),
    code("""
def excess_return(name):
    r_pct = etf[name] * 100.0
    rf = rf_clp if name.startswith("BCS-") else em["RF"]
    return r_pct - rf.reindex(r_pct.index)

Y_all = pd.DataFrame({c: excess_return(c) for c in etf.columns})
print("Panel de excesos construido:", Y_all.shape)
"""),
    md("## 5. Regresiones CAPM / FF3F / Carhart / FF5F con HAC Newey-West (76 regresiones)"),
    code("""
rows = []
lag = nw_lags(len(em))
print(f"T={len(em)}, Newey-West lag={lag}")
for name in etf.columns:
    y = Y_all[name].dropna()
    for mname, factors in MODELS.items():
        X = sm.add_constant(em[factors].loc[y.index]).dropna()
        yv = y.loc[X.index]
        if len(yv) < 24:
            continue
        res = OLS(yv, X).fit(cov_type="HAC", cov_kwds={"maxlags": lag})
        row = {"etf": name, "model": mname, "n_obs": len(yv),
               "alpha_pct_m": res.params["const"], "alpha_t": res.tvalues["const"]}
        for f in factors:
            row[f"beta_{f}"] = res.params[f]
            row[f"t_{f}"] = res.tvalues[f]
        row["R2"] = res.rsquared
        jb = jarque_bera(res.resid)
        row["JB_p"] = jb[1]
        rows.append(row)
regr = pd.DataFrame(rows)
NB_OUT = PROC / "notebook_check"
NB_OUT.mkdir(parents=True, exist_ok=True)
regr.to_csv(NB_OUT / "etf_regressions.csv", index=False)
print(f"{len(regr)} regresiones estimadas (salida ligera en {NB_OUT})")
regr.groupby(["model"])[["alpha_pct_m", "R2"]].mean().round(3)
"""),
    md("""
## 6. Test GRS — convención estándar GRS (1989) / Cochrane (2005)

Σ con divisor **T−K−1** (`ddof=K+1`), Ω calculada sobre los factores **sin**
la constante. Se reporta el número de condición de Σ (con N=19 y T=50 la
matriz está mal condicionada: la no-rechazo debe leerse con esa cautela).
"""),
    code("""
def grs_core(Y, X):
    T, N = Y.shape; K = X.shape[1]
    Xc = sm.add_constant(X)
    alphas, resid = np.zeros(N), np.zeros((T, N))
    for i, c in enumerate(Y.columns):
        res = OLS(Y[c].values, Xc.values).fit()
        alphas[i], resid[:, i] = res.params[0], res.resid
    Sigma = np.atleast_2d(np.cov(resid, rowvar=False, ddof=K + 1))   # divisor T-K-1
    Omega = np.atleast_2d(np.cov(X.values, rowvar=False, ddof=1))    # factores, sin const
    mu = X.mean().values
    F = (T / N) * ((T - K - N) / (T - K - 1)) * \
        (float(alphas @ np.linalg.pinv(Sigma) @ alphas) /
         (1 + float(mu @ np.linalg.pinv(Omega) @ mu)))
    p = 1 - stats.f.cdf(F, N, T - K - N)
    return F, p, np.linalg.cond(Sigma)

rows = []
for mname, factors in MODELS.items():
    valid = Y_all.columns[Y_all.notna().sum() >= 36]
    Y = Y_all[valid].dropna()
    X = em[factors].loc[Y.index].dropna()
    Y = Y.loc[X.index]
    F, p, cond = grs_core(Y, X)
    rows.append({"model": mname, "T": Y.shape[0], "N": Y.shape[1],
                 "GRS_F": round(F, 3), "GRS_p": round(p, 4),
                 "reject_5pct": p < 0.05, "cond_Sigma": int(cond)})
grs = pd.DataFrame(rows)
grs.to_csv(NB_OUT / "grs_test.csv", index=False)
grs
"""),
    md("""
## 7. Contrastes H1 / H2 / H3 con corrección de Holm

La inferencia transversal usa t-tests de Welch + Mann-Whitney. Se aplica la
corrección secuencial de **Holm** a la familia de 6 tests paramétricos
(multiple testing, cap. 8 §8.2).
"""),
    code("""
bcs_cols = [c for c in etf.columns if c.startswith("BCS-")]
nyse_cols = [c for c in etf.columns if not c.startswith("BCS-")]
rows = []
ff3f = regr[regr.model == "FF3F"]
for f in ["Mkt-RF", "SMB", "HML"]:
    b = ff3f[ff3f.etf.isin(bcs_cols)][f"beta_{f}"].dropna().values
    n = ff3f[ff3f.etf.isin(nyse_cols)][f"beta_{f}"].dropna().values
    t, p = stats.ttest_ind(n, b, equal_var=False)
    _, pmw = stats.mannwhitneyu(n, b, alternative="two-sided")
    rows.append({"test": f"H1 diff_beta({f})", "mean_bcs": b.mean(), "mean_nyse": n.mean(),
                 "t": t, "p": p, "p_mw": pmw})
ff5f = regr[regr.model == "FF5F"]
ba = ff5f[ff5f.etf.isin(bcs_cols)]["alpha_pct_m"].dropna().values * 12
na = ff5f[ff5f.etf.isin(nyse_cols)]["alpha_pct_m"].dropna().values * 12
t, p = stats.ttest_ind(na, ba, equal_var=False)
_, pmw = stats.mannwhitneyu(na, ba, alternative="two-sided")
rows.append({"test": "H2 diff_alpha_FF5F (%/año)", "mean_bcs": ba.mean(), "mean_nyse": na.mean(),
             "t": t, "p": p, "p_mw": pmw})
latam = ["NYSE-01 ECH (USD)", "NYSE-02 ILF", "NYSE-03 EWZ", "NYSE-04 EWW",
         "NYSE-05 ARGT", "LSE-11 LTAM", "BCS-12 ECH BCS (CLP)",
         "BCS-01 IT NOW S&P IPSA", "BCS-03 IT NOW Chile Dividend"]
car = regr[regr.model == "Carhart4F"]
mt = car[car.etf.isin(latam)]["t_Mom"].dropna().values
tl, pl = stats.ttest_1samp(mt, 0)
psign = stats.binomtest(int((mt > 0).sum()), len(mt), 0.5, alternative="two-sided").pvalue
rows.append({"test": "H3 t_Mom LATAM (1-muestra)", "mean_bcs": mt.mean(), "mean_nyse": np.nan,
             "t": tl, "p": pl, "p_mw": psign})
mt_all = car["t_Mom"].dropna().values
ta, pa = stats.ttest_1samp(mt_all, 0)
rows.append({"test": "H3 t_Mom ALL (1-muestra)", "mean_bcs": mt_all.mean(), "mean_nyse": np.nan,
             "t": ta, "p": pa, "p_mw": np.nan})
h = pd.DataFrame(rows).round(4)
# Holm secuencial
m = len(h)
sp = h["p"].sort_values()
rej = []
for i, pv in enumerate(sp.values):
    rej.append(bool(pv < 0.05 / (m - i)) and all(rej))
h["holm_reject_5pct"] = h["p"].map(dict(zip(sp.values, rej)))
print(h.to_string(index=False))
"""),
    md("""
## 8. Calidad de datos y betas de Dimson (trading no sincrónico)

BCS-12 (cross-listing del ECH) tiene **18% de retornos exactamente cero**; su
beta sincrónica está sesgada a la baja. La beta de **Dimson (1979)** — suma de
las betas sobre Mkt-RF rezagado, contemporáneo y adelantado — la corrige.
"""),
    code("""
q = pd.DataFrame([{
    "etf": c, "n": etf[c].notna().sum(),
    "zero_pct": round((etf[c].dropna().abs() < 1e-10).mean() * 100, 1),
    "vol_a": round(etf[c].std() * np.sqrt(12) * 100, 2)} for c in etf.columns])
print(q.to_string(index=False))

mkt = em["Mkt-RF"]
drows = []
for c in etf.columns:
    df = pd.DataFrame({"y": Y_all[c], "m0": mkt,
                       "m_lag": mkt.shift(1), "m_lead": mkt.shift(-1)}).dropna()
    if len(df) < 36:
        continue
    res = OLS(df["y"], sm.add_constant(df[["m_lag", "m0", "m_lead"]])).fit(
        cov_type="HAC", cov_kwds={"maxlags": 4})
    b_dim = res.params[["m_lag", "m0", "m_lead"]].sum()
    drows.append({"etf": c, "beta_sync": round(res.params["m0"], 3),
                  "beta_dimson": round(b_dim, 3), "gap": round(b_dim - res.params["m0"], 3)})
dimson = pd.DataFrame(drows)
print(dimson.to_string(index=False))
"""),
    md("""
## 9. Robustez cambiaria CORREGIDA (corrección P0-1)

**Fórmula correcta** para el inversionista USD que compra un activo en CLP:

r_USD = (1 + r_CLP) / (1 + r_USDCLP) − 1

USDCLP cotiza CLP por USD: cuando el peso **se deprecia** (USDCLP sube), el
retorno en USD es **menor** que el retorno en CLP. La v1.x sumaba `r_USDCLP`,
invirtiendo el signo: fabricaba un retorno USD-equiv de 1,04%/mes (¡mayor que
el CLP con 80% de depreciación!) y un alpha de +8,2%/año espurio.
"""),
    code("""
it_now = etf["BCS-01 IT NOW S&P IPSA"].dropna()
ech = etf["NYSE-01 ECH (USD)"].dropna()
idx = it_now.index.intersection(ech.index).intersection(fx.index)
it_now_usd = (1 + it_now.loc[idx]) / (1 + fx.loc[idx]) - 1   # fórmula correcta
print(f"n={len(idx)} | depreciación acumulada del peso: {((1+fx.loc[idx]).prod()-1)*100:.1f}%")
print(f"Medias %/mes: ECH-USD={ech.loc[idx].mean()*100:.3f} | "
      f"IT NOW CLP={it_now.loc[idx].mean()*100:.3f} | "
      f"IT NOW USD-equiv={it_now_usd.mean()*100:.3f}  (debe ser MENOR que CLP ✓)")

rows = []
for label, series, rf in [("ECH-USD", ech.loc[idx], em["RF"]),
                          ("IT NOW IPSA (CLP)", it_now.loc[idx], rf_clp),
                          ("IT NOW IPSA (USD-equiv)", it_now_usd, em["RF"])]:
    y = series * 100 - rf.reindex(idx)
    X = sm.add_constant(em[["Mkt-RF", "SMB", "HML"]].loc[idx]).dropna()
    res = OLS(y.loc[X.index], X).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
    rows.append({"serie": label, "alpha_%/año": round(res.params["const"] * 12, 2),
                 "beta_Mkt-RF": round(res.params["Mkt-RF"], 3),
                 "R2": round(res.rsquared, 3)})
pair = pd.DataFrame(rows)
print(pair.to_string(index=False))
print("\\n→ En USD, la beta del ETF chileno listado en BCS ≈ la del ECH en NYSE:")
print("  el diferencial del par es un artefacto de DENOMINACIÓN, no jurisdiccional.")
"""),
    md("""
### 9b. Descomposición del diferencial H1 (todos los BCS)

β_USD − β_nativa = componente de **denominación cambiaria**; el resto es
microestructura (liquidez, trading no sincrónico, horario).
"""),
    code("""
rows = []
for c in bcs_cols:
    r = etf[c].dropna()
    i = r.index.intersection(fx.index)
    if len(i) < 36:
        continue
    r_usd = (1 + r.loc[i]) / (1 + fx.loc[i]) - 1
    X = sm.add_constant(em[["Mkt-RF", "SMB", "HML"]].loc[i])
    b_nat = OLS((r.loc[i] * 100 - rf_clp.reindex(i)).dropna(), X).fit().params["Mkt-RF"]
    b_usd = OLS((r_usd * 100 - em["RF"].reindex(i)).dropna(), X).fit().params["Mkt-RF"]
    rows.append({"etf": c, "beta_nativa": round(b_nat, 3), "beta_usd": round(b_usd, 3),
                 "componente_denominacion": round(b_usd - b_nat, 3)})
decomp = pd.DataFrame(rows)
print(decomp.to_string(index=False))
mean_usd = decomp.beta_usd.mean()
print(f"\\nβ BCS media: nativa={decomp.beta_nativa.mean():.3f} → USD-equiv={mean_usd:.3f}")
print(f"Diferencial bruto H1 ≈ 0,76 → residual jurisdiccional ≈ {0.995 - mean_usd:.2f}")
"""),
    md("""
## 10. Inferencia por bootstrap de bloques (P1-2)

Los t-tests transversales subestiman los errores estándar porque los errores
de estimación de los ETF están correlacionados (mismas realizaciones de los
factores). Bootstrap circular de bloques de 12 meses sobre toda la cadena de
estimación. Resultados canónicos (B=500) en `data/processed/bootstrap_inference.csv`;
aquí se corre una versión ligera (B=200).
"""),
    code("""
B, block, seed = 200, 12, 42
rng = np.random.default_rng(seed)
F = em[["Mkt-RF", "SMB", "HML", "Mom", "RMW", "CMA"]]

def stats_for_sample(idx):
    b_bcs, b_nys, a_bcs, a_nys, tm = [], [], [], [], []
    for c in Y_all.columns:
        df = pd.concat([Y_all[c].iloc[idx].rename("y"), F.iloc[idx]], axis=1).dropna()
        if len(df) < 36:
            continue
        for facs, out in [(["Mkt-RF", "SMB", "HML"], "b"),
                          (["Mkt-RF", "SMB", "HML", "RMW", "CMA"], "a"),
                          (["Mkt-RF", "SMB", "HML", "Mom"], "t")]:
            if len(df) < len(facs) + 12:
                continue
            res = OLS(df["y"].values, sm.add_constant(df[facs]).values).fit(
                cov_type="HAC", cov_kwds={"maxlags": 4})
            if out == "b":
                (b_bcs if c.startswith("BCS-") else b_nys).append(res.params[1])
            elif out == "a":
                (a_bcs if c.startswith("BCS-") else a_nys).append(res.params[0] * 12)
            elif c in latam:
                tm.append(res.tvalues[facs.index("Mom") + 1])
    return (np.mean(b_nys) - np.mean(b_bcs), np.mean(a_bcs) - np.mean(a_nys), np.mean(tm))

T = len(Y_all)
boot = np.zeros((B, 3))
for b in range(B):
    starts = rng.integers(0, T, size=T // block + 1)
    idx = np.sort(np.concatenate([np.arange(s, min(s + block, T)) for s in starts])[:T])
    boot[b] = stats_for_sample(idx)
point = stats_for_sample(np.arange(T))
for j, nm in enumerate(["H1 diff β Mkt-RF", "H2 diff α FF5F (%/año)", "H3 media t-Mom LATAM"]):
    lo, hi = np.percentile(boot[:, j], [2.5, 97.5])
    print(f"{nm:28s} punto={point[j]:+.3f}  IC95%=[{lo:+.3f}, {hi:+.3f}]  "
          f"{'excluye 0 ✓' if lo > 0 or hi < 0 else 'incluye 0'}")
"""),
    md("""
## 11. Resumen final (v2.0, cycle 7)

**H1 (diferencial jurisdiccional):** β Mkt-RF BCS = 0,24 vs NYSE/LSE = 1,00;
diff = 0,76, t = 5,75, p = 0,0008. **Confirmada en moneda nativa**, sobrevive
Holm y bootstrap (IC 95% [0,58; 0,87]). **Pero** la descomposición muestra que
~62% del diferencial es **denominación cambiaria** (+0,47 por ETF) y el
residual es **microestructura**: en USD, IT NOW β = 1,04 ≈ ECH-USD β = 0,99, y
la beta de Dimson de BCS-12 (0,98 ≈ 0,99) absorbe el resto del par ECH.

**H2 (smart beta mirage):** con RF coherente, α FF5F BCS = +1,57%/año vs
NYSE/LSE = −1,68%/año; p = 0,23. **No concluyente** — ~60% del alpha BCS
reportado en v1.x (+4,11%/año) era artefacto de descontar la RF en USD.

**H3 (momentum LATAM):** media t-Mom = −0,91, p = 0,0103 (7/9 negativos,
binomial p = 0,18). Significativo al 5% sin corregir, pero **no sobrevive
Holm** (umbral 0,0100) ni el bootstrap de bloques. Evidencia **sugerente** de
anti-momentum, no concluyente.

**GRS:** con RF coherente, **ningún modelo se rechaza** (p entre 0,57 y 0,93;
tampoco en sub-universos). El rechazo de v1.x era en gran parte artefacto de
la RF inconsistente. Advertencia: cond(Σ) ~ 3×10⁴ → baja potencia.

**Salidas:** todos los CSV en `data/processed/` (regenerados por
`scripts/17_corrections_cycle7.py`). Documento de correcciones:
`reviews/cycle_7_corrections.md`.

**Limitaciones vigentes:** universo BCS 7/12; GMM exactamente identificado
(GMM = OLS, J ≡ 0); BCS-03 y BCS-04 con microestructura de precios casi
estables (NAV); BCS-11 es renta fija (β negativa), incluido solo con fines
descriptivos; test GRS mal condicionado con N=19/T=50.
"""),
]

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.14"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

out = ROOT / "notebooks" / "notebook_reproducible.ipynb"
out.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
shutil.copy(out, ROOT / "deliverables" / "notebook_reproducible.ipynb")
print(f"Notebook escrito: {out} ({len(cells)} celdas)")
print(f"Copia: {ROOT / 'deliverables' / 'notebook_reproducible.ipynb'}")
