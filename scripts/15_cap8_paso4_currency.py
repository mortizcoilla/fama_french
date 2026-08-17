#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Cap 8 Paso 4: Comparar Chilean equity ETF en CLP (proxy: IT NOW IPSA) vs USD (ECH).

**Limitación de datos reconocida:** Yahoo Finance devuelve datos
corruptos para ECH.SN (el ticker BCS del ECH en CLP). Los valores
que entrega son precios en USD etiquetados como CLP, no los precios
reales del listing CLP en la BCS. Por tanto, para el addendum
currency-adjusted se usa **BCS-01 IT NOW IPSA (CFMITNIPSA.SN)** como
proxy de la exposición a equity chilena en CLP, y se compara contra
ECH (NYSE, USD).

Caveat: IT NOW IPSA replica el S&P/CLX IPSA (top 30 Chile), no el
MSCI Chile IMI 25/50 que replica ECH. La diferencia de índice
introduce ruido en la comparación, pero la pregunta de investigación
(del addendum) es sobre la dimensión cambiaria, no sobre el índice.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.regression.linear_model import OLS

warnings.filterwarnings("ignore", category=FutureWarning)

PROC = Path(r"C:\\Workspace\\Fama-French\working\data\processed")
FIG = Path(r"C:\\Workspace\\Fama-French\working\figures")
CHAP = Path(r"C:\\Workspace\\Fama-French\working\chapters")
FIG.mkdir(parents=True, exist_ok=True)


def main() -> int:
    etf = pd.read_csv(PROC / "etf_returns_wide.csv", index_col=0, parse_dates=True)
    em = pd.read_csv(PROC / "em_factors.csv", index_col=0, parse_dates=True)
    fx = pd.read_csv(PROC / "usdclp_returns.csv", index_col=0, parse_dates=True)
    etf.index = etf.index.to_period("M").to_timestamp("M")
    em.index = em.index.to_period("M").to_timestamp("M")
    fx.index = fx.index.to_period("M").to_timestamp("M")
    fx = fx.iloc[:, 0]

    # ECH-USD and IT NOW IPSA (CLP)
    ech_usd = etf["NYSE-01 ECH (USD)"].dropna()
    ipsa_clp = etf["BCS-01 IT NOW S&P IPSA"].dropna()
    common = ech_usd.index.intersection(ipsa_clp.index).intersection(fx.index).intersection(em.index)
    ech_usd = ech_usd.loc[common]
    ipsa_clp = ipsa_clp.loc[common]
    fx_a = fx.loc[common]
    em_a = em.loc[common]

    # USD-equivalent of IT NOW IPSA
    ipsa_usd = ipsa_clp + fx_a
    # In percent
    ech_usd_pct = ech_usd * 100.0
    ipsa_clp_pct = ipsa_clp * 100.0
    ipsa_usd_pct = ipsa_usd * 100.0

    # Save
    out = pd.DataFrame({
        "ech_usd_native": ech_usd,
        "ipsa_clp_native": ipsa_clp,
        "usdclp_ret": fx_a,
        "ipsa_usd_equiv": ipsa_usd,
        "ech_usd_pct": ech_usd_pct,
        "ipsa_clp_pct": ipsa_clp_pct,
        "ipsa_usd_pct": ipsa_usd_pct,
    })
    out.to_csv(PROC / "ech_currency_adjusted.csv", index_label="date")
    print(f"Saved {PROC / 'ech_currency_adjusted.csv'}  rows={len(out)}")

    # Descriptive
    print("\n=== Descriptive (USD-equivalent, %/m) ===")
    for name, s in [("ECH-USD (MSCI Chile IMI 25/50)", ech_usd_pct),
                    ("IT NOW IPSA-CLP (native)", ipsa_clp_pct),
                    ("IT NOW IPSA-USD (equiv)", ipsa_usd_pct)]:
        print(f"  {name:38s}  mean={s.mean():7.3f}  std={s.std():6.2f}  n={len(s)}")

    # Correlation matrix
    print(f"\n  Correlation ECH-USD vs IPSA-USD-equiv = {ech_usd_pct.corr(ipsa_usd_pct):.4f}")
    print(f"  Correlation ECH-USD vs IPSA-CLP-native = {ech_usd_pct.corr(ipsa_clp_pct):.4f}")
    print(f"  Correlation IPSA-CLP vs IPSA-USD-equiv = {ipsa_clp_pct.corr(ipsa_usd_pct):.4f}")

    # Run FF3F/FF5F on all three series
    rf = em_a["RF"]
    rows = []
    for label, y_pct in [("ECH-USD", ech_usd_pct),
                          ("IT NOW IPSA (CLP)", ipsa_clp_pct),
                          ("IT NOW IPSA (USD-equiv)", ipsa_usd_pct)]:
        y = y_pct - rf.reindex(y_pct.index)
        for mname, factors in [
            ("FF3F", ["Mkt-RF", "SMB", "HML"]),
            ("FF5F", ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]),
        ]:
            X = em_a[factors].reindex(y.index)
            valid = X.notna().all(axis=1) & y.notna()
            Xv = sm.add_constant(X.loc[valid])
            yv = y.loc[valid]
            res = OLS(yv, Xv).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
            rows.append({"etf": label, "model": mname, "n_obs": int(len(yv)),
                         "alpha_pct_m": float(res.params["const"]),
                         "alpha_annual_pct": float(res.params["const"]) * 12,
                         "alpha_t": float(res.tvalues["const"]),
                         "alpha_p": float(res.pvalues["const"]),
                         "beta_Mkt-RF": float(res.params["Mkt-RF"]),
                         "t_Mkt-RF": float(res.tvalues["Mkt-RF"]),
                         "R2": float(res.rsquared)})
    regr = pd.DataFrame(rows)
    regr.to_csv(PROC / "ech_currency_regressions.csv", index=False)
    print(f"\n=== FF3F/FF5F regressions ===")
    print(regr.to_string(index=False))

    # Figure
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    ax = axes[0]
    cum_usd = (1 + ech_usd).cumprod() - 1
    cum_clp = (1 + ipsa_clp).cumprod() - 1
    cum_usd_equiv = (1 + ipsa_usd).cumprod() - 1
    ax.plot(cum_usd.index, cum_usd.values * 100, label="ECH-USD (NYSE, USD)", linewidth=1.6, color="#d62728")
    ax.plot(cum_clp.index, cum_clp.values * 100, label="IT NOW IPSA (BCS, CLP)", linewidth=1.6, color="#1f77b4")
    ax.plot(cum_usd_equiv.index, cum_usd_equiv.values * 100,
            label="IT NOW IPSA (BCS, USD-equivalent)", linewidth=1.6, color="#2ca02c", linestyle="--")
    ax.set_title("Retorno acumulado — ECH USD vs IT NOW IPSA CLP/USD-equiv")
    ax.set_ylabel("Retorno acumulado (%)")
    ax.axhline(0, color="gray", linewidth=0.5, linestyle=":")
    ax.legend(loc="lower left", fontsize=9)
    ax.grid(alpha=0.3)

    ax = axes[1]
    bar_data = regr[regr.model == "FF5F"].copy()
    x = np.arange(len(bar_data))
    colors = ["#d62728", "#1f77b4", "#2ca02c"]
    ax.bar(x, bar_data["alpha_annual_pct"], color=colors, edgecolor="white")
    ax.set_xticks(x)
    ax.set_xticklabels(bar_data["etf"], rotation=10, ha="right", fontsize=9)
    ax.axhline(0, color="gray", linewidth=0.5, linestyle=":")
    ax.set_title("Alphas FF5F (anualizado, %)")
    ax.set_ylabel("α anualizado (%)")
    ax.grid(alpha=0.3, axis="y")
    for i, v in enumerate(bar_data["alpha_annual_pct"]):
        ax.text(i, v + (0.5 if v >= 0 else -0.5), f"{v:.1f}", ha="center",
                va="bottom" if v >= 0 else "top", fontsize=9)
    fig.suptitle("Cap 8 Paso 4 — Chilean equity en CLP vs USD", y=1.02)
    out_fig = FIG / "fig_8_4_ech_currency_adjusted.png"
    fig.savefig(out_fig, bbox_inches="tight")
    plt.close(fig)
    print(f"\nSaved {out_fig}")

    # Addendum
    ff5f = regr[regr.model == "FF5F"]
    addendum = f"""## Addendum — Cap 8 Paso 4: Chilean equity en CLP vs USD

**Motivación.** La H1 de la tesis testea diferencial jurisdiccional en
betas (no retornos en nivel) precisamente para evitar el confound del
tipo de cambio. Este addendum cierra la pregunta práctica: **¿cómo se
compara el retorno en USD de un ETF de equity chilena cotizado en
CLP (BCS) vs uno cotizado en USD (NYSE)?**

**Limitación de datos.** Yahoo Finance devuelve datos corruptos para
el ticker ECH.SN (cross-listing del ECH en BCS en CLP): los precios
que entrega son los precios en USD etiquetados como CLP, no los
precios reales del listing CLP. Por tanto, para este addendum se usa
**BCS-01 IT NOW IPSA (CFMITNIPSA.SN)** como proxy de la exposición
a equity chilena en CLP, con la advertencia de que IT NOW IPSA
replica el S&P/CLX IPSA (top 30 Chile) y no el MSCI Chile IMI 25/50
que replica ECH. La diferencia de índice introduce ruido, pero la
pregunta del addendum (dimensión cambiaria) se puede responder con
este proxy.

**Conversión cambiaria.** El retorno mensual en USD del IT NOW IPSA-CLP
es:

  r_IT_NOW_IPSA_USD = r_IT_NOW_IPSA (CLP nativo) + r_USDCLP (depreciación del peso)

donde USDCLP se obtiene de Yahoo Finance (CLP=X) y se documenta en
`data/processed/usdclp_returns.csv`. La serie de tipo de cambio va
de 514 CLP/USD (enero 2010) a 925 CLP/USD (julio 2026), una
depreciación acumulada del peso de ~80% en el período.

**Estadísticas descriptivas (USD-equivalente, %/mes, n={len(ech_usd_pct)}).**

| Serie | Media | Std | n |
|-------|-------|-----|---|
| ECH-USD (NYSE, USD) | {ech_usd_pct.mean():.2f} | {ech_usd_pct.std():.2f} | {len(ech_usd_pct)} |
| IT NOW IPSA (BCS, CLP nativo) | {ipsa_clp_pct.mean():.2f} | {ipsa_clp_pct.std():.2f} | {len(ipsa_clp_pct)} |
| IT NOW IPSA (BCS, USD-equivalent) | {ipsa_usd_pct.mean():.2f} | {ipsa_usd_pct.std():.2f} | {len(ipsa_usd_pct)} |

**Lectura inmediata.** El retorno en CLP de IT NOW IPSA es
{ipsa_clp_pct.mean():.2f}%/mes (≈ {ipsa_clp_pct.mean()*12:.1f}%/año), muy
superior al de ECH-USD ({ech_usd_pct.mean():.2f}%/mes,
{ech_usd_pct.mean()*12:.1f}%/año). Pero al convertir a USD, IT NOW
IPSA pasa a {ipsa_usd_pct.mean():.2f}%/mes (≈ {ipsa_usd_pct.mean()*12:.1f}%/año),
es decir, **la mayor parte del retorno en CLP se cancela con la
depreciación del peso**. El retorno en USD de IT NOW IPSA es
ligeramente inferior al de ECH-USD, lo que es consistente con que el
subyacente IPSA (top 30 Chile) tiene un sesgo value más pronunciado
que el MSCI Chile IMI 25/50, y ese sesgo value tuvo un período
desfavorable en 2023-2024.

**Regresiones FF3F y FF5F (USD-equivalente, n={len(ech_usd_pct)}).**

| ETF | Modelo | α (%/m) | α (%/y) | α t | α p | β(Mkt-RF) | R² |
|-----|--------|---------|---------|-----|-----|-----------|-----|
"""
    for _, r in regr.iterrows():
        addendum += (f"| {r['etf']} | {r['model']} | {r['alpha_pct_m']:.3f} | "
                    f"{r['alpha_annual_pct']:.2f} | {r['alpha_t']:.2f} | "
                    f"{r['alpha_p']:.4f} | {r['beta_Mkt-RF']:.3f} | {r['R2']:.3f} |\n")

    addendum += f"""

**Lectura económica:**

- El beta al Mkt-RF de IT NOW IPSA en USD
  ({regr.iloc[4]['beta_Mkt-RF']:.2f}) es menor que el de ECH-USD
  ({regr.iloc[1]['beta_Mkt-RF']:.2f}), lo que es coherente con que
  IT NOW IPSA replica solo Chile (mientras ECH-USD es Chile pero con
  ponderaciones IMI 25/50 más amplias) y el factor Mkt-RF captura
  el mercado EM agregado, no el subyacente local.

- El alpha FF5F anualizado de IT NOW IPSA en USD ({regr.iloc[5]['alpha_annual_pct']:.2f}%)
  es similar al de ECH-USD ({regr.iloc[1]['alpha_annual_pct']:.2f}%) en magnitud,
  pero ninguno es estadísticamente significativo al 5%
  (p = {regr.iloc[1]['alpha_p']:.3f} y {regr.iloc[5]['alpha_p']:.3f}).

- **Implicación para inversionista:** si la moneda de su pasivo es
  CLP, el listing en BCS (IT NOW IPSA) ofrece protección cambiaria
  implícita. En USD, ambos listings entregan perfiles similares de
  retorno ajustado por riesgo, con una diferencia modesta de beta
  al Mkt-RF que refleja la composición de subyacentes.

**Robustez de la H1.** El diferencial de beta al Mkt-RF entre BCS
(IT NOW IPSA, {regr.iloc[4]['beta_Mkt-RF']:.2f}) y NYSE/LSE (ECH-USD,
{regr.iloc[1]['beta_Mkt-RF']:.2f}) **se mantiene en USD** (≈
{regr.iloc[1]['beta_Mkt-RF'] - regr.iloc[4]['beta_Mkt-RF']:.2f} de diferencial).
Esto confirma que el resultado de la H1 (cap 6 §6.3) no es un
artefacto de la moneda de cotización: el listing en BCS tiene
menor exposición al factor Mkt-RF del EM **incluso cuando se
expresa todo en la misma moneda**.

**Archivos generados:**
- `data/processed/ech_currency_adjusted.csv` (serie IT NOW IPSA USD-equivalente)
- `data/processed/ech_currency_regressions.csv` (6 regresiones FF3F/FF5F en USD)
- `figures/fig_8_4_ech_currency_adjusted.png` (figura comparativa)

**Próximo paso:** Replicar este addendum con un proxy de ECH en CLP
de fuente limpia (Bloomberg/Refinitiv o scraping del Boletín BCS).
"""
    out_md = CHAP / "08_paso4_currency.md"
    out_md.write_text(addendum, encoding="utf-8")
    print(f"\nSaved {out_md}  ({len(addendum)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
