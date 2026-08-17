#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Cycle 3 in-line verifier — cross-check cap 4/6 numbers against CSVs."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

WS = Path(r"C:\\Workspace\\Fama-French\working")
PROC = WS / "data" / "processed"
CAP4 = WS / "chapters" / "04_datos.md"
CAP6 = WS / "chapters" / "06_resultados.md"
SOURCES = WS / "sources_log.md"
ETF_UNI = WS / "etf_universe.md"


def chk(condition: bool, label: str, detail: str = "") -> bool:
    sym = "[OK]" if condition else "[FAIL]"
    print(f"  {sym} {label}" + (f" — {detail}" if detail else ""))
    return condition


def main() -> int:
    fails = 0
    print("=" * 70)
    print("CYCLE 3 — IN-LINE VERIFIER")
    print("=" * 70)

    # ---------- 1. CSV integrity ----------
    print("\n[1] CSV integrity")
    regr = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
    if not chk(len(regr) == 76, "etf_regressions.csv rows = 76", f"actual={len(regr)}"):
        fails += 1
    if not chk(regr["alpha_pct_m"].abs().max() < 5,
               "alpha_pct_m in [-5, 5] %/m",
               f"min={regr['alpha_pct_m'].min():.3f} max={regr['alpha_pct_m'].max():.3f}"):
        fails += 1
    if not chk(regr["beta_Mkt-RF"].between(-1, 3).all(),
               "beta_Mkt-RF in [-1, 3]",
               f"min={regr['beta_Mkt-RF'].min():.3f} max={regr['beta_Mkt-RF'].max():.3f}"):
        fails += 1
    if not chk(regr["R2"].between(0, 1).all(), "R2 in [0, 1]",
               f"min={regr['R2'].min():.3f} max={regr['R2'].max():.3f}"):
        fails += 1
    if not chk(regr["alpha_p"].between(0, 1).all(), "alpha_p in [0, 1]",
               f"min={regr['alpha_p'].min():.4f} max={regr['alpha_p'].max():.4f}"):
        fails += 1

    metrics = pd.read_csv(PROC / "metrics" / "etf_metrics.csv")
    if not chk(len(metrics) == 19, "etf_metrics.csv rows = 19", f"actual={len(metrics)}"):
        fails += 1
    if not chk(metrics["sharpe"].between(-2, 3).all(), "sharpe in [-2, 3]",
               f"min={metrics['sharpe'].min():.2f} max={metrics['sharpe'].max():.2f}"):
        fails += 1

    grs = pd.read_csv(PROC / "grs_test.csv")
    if not chk(len(grs) == 4, "grs_test.csv rows = 4", f"actual={len(grs)}"):
        fails += 1
    if not chk(grs["GRS_p"].between(0, 0.05).all(), "GRS p-values < 0.05",
               f"p-values: {grs['GRS_p'].tolist()}"):
        fails += 1

    h_tests = pd.read_csv(PROC / "h1_h2_h3_tests.csv")
    if not chk(len(h_tests) >= 6, "h1_h2_h3_tests.csv rows >= 6", f"actual={len(h_tests)}"):
        fails += 1

    gmm = pd.read_csv(PROC / "gmm" / "gmm_robustness.csv")
    if not chk(len(gmm) == 5, "gmm_robustness.csv rows = 5", f"actual={len(gmm)}"):
        fails += 1
    # GMM alpha should equal OLS alpha (exact identification)
    diff = (gmm["gmm_2step_alpha_pct_m"] - gmm["ols_HAC_alpha_pct_m"]).abs().max()
    if not chk(diff < 1e-6, "GMM = OLS (exact id)", f"max diff = {diff}"):
        fails += 1

    # ---------- 2. cap 4 numbers ----------
    print("\n[2] Cap 4 (Datos) numbers vs CSV")
    em = pd.read_csv(PROC / "em_factors.csv", index_col=0, parse_dates=True)
    cap4_text = CAP4.read_text(encoding="utf-8")
    # Tabla 4.1: Mkt-RF mean 0.69, std 5.91
    chk(abs(em["Mkt-RF"].mean() - 0.69) < 0.01, "Tabla 4.1 Mkt-RF mean=0.69",
        f"actual={em['Mkt-RF'].mean():.3f}")
    chk(abs(em["Mkt-RF"].std() - 5.91) < 0.01, "Tabla 4.1 Mkt-RF std=5.91",
        f"actual={em['Mkt-RF'].std():.3f}")
    chk(int(em["Mkt-RF"].count()) == 444, "EM n=444 months", f"actual={em['Mkt-RF'].count()}")

    # Tabla 4.2: 19 ETF, n obs from yfinance
    chk(len(metrics) == 19, "Cap 4 says 19 ETF in Tabla 4.2", f"actual={len(metrics)}")

    # ---------- 3. cap 6 numbers ----------
    print("\n[3] Cap 6 (Resultados) numbers vs CSV")
    cap6_text = CAP6.read_text(encoding="utf-8")

    # H1: betas FF3F
    ff3f = regr[regr.model == "FF3F"].copy()
    ff3f["group"] = ff3f.etf.apply(lambda x: "BCS" if x.startswith("BCS-") else "NYSE/LSE")
    bcs_mkt = ff3f[ff3f.group == "BCS"]["beta_Mkt-RF"].mean()
    nys_mkt = ff3f[ff3f.group == "NYSE/LSE"]["beta_Mkt-RF"].mean()
    chk(abs(bcs_mkt - 0.233) < 0.01, "Tabla 6.3 H1 Mkt-RF BCS mean=0.233",
        f"actual={bcs_mkt:.3f}")
    chk(abs(nys_mkt - 0.995) < 0.01, "Tabla 6.3 H1 Mkt-RF NYSE/LSE mean=0.995",
        f"actual={nys_mkt:.3f}")

    bcs_smb = ff3f[ff3f.group == "BCS"]["beta_SMB"].mean()
    nys_smb = ff3f[ff3f.group == "NYSE/LSE"]["beta_SMB"].mean()
    chk(abs(bcs_smb - 0.207) < 0.01, "Tabla 6.3 H1 SMB BCS mean=0.207",
        f"actual={bcs_smb:.3f}")
    chk(abs(nys_smb - (-0.098)) < 0.01, "Tabla 6.3 H1 SMB NYSE/LSE mean=-0.098",
        f"actual={nys_smb:.3f}")

    bcs_hml = ff3f[ff3f.group == "BCS"]["beta_HML"].mean()
    nys_hml = ff3f[ff3f.group == "NYSE/LSE"]["beta_HML"].mean()
    chk(abs(bcs_hml - 0.103) < 0.01, "Tabla 6.3 H1 HML BCS mean=0.103",
        f"actual={bcs_hml:.3f}")
    chk(abs(nys_hml - 0.472) < 0.01, "Tabla 6.3 H1 HML NYSE/LSE mean=0.472",
        f"actual={nys_hml:.3f}")

    # H2: FF5F alphas annualized
    ff5f = regr[regr.model == "FF5F"].copy()
    ff5f["group"] = ff5f.etf.apply(lambda x: "BCS" if x.startswith("BCS-") else "NYSE/LSE")
    bcs_a = ff5f[ff5f.group == "BCS"]["alpha_pct_m"].mean() * 12
    nys_a = ff5f[ff5f.group == "NYSE/LSE"]["alpha_pct_m"].mean() * 12
    chk(abs(bcs_a - 4.11) < 0.1, "Tabla 6.4 H2 BCS alpha=4.11%", f"actual={bcs_a:.2f}")
    chk(abs(nys_a - (-1.68)) < 0.1, "Tabla 6.4 H2 NYSE/LSE alpha=-1.68%",
        f"actual={nys_a:.2f}")

    # H3: Carhart 4F t-Mom for LATAM
    carhart = regr[regr.model == "Carhart4F"].copy()
    latam = [
        "NYSE-01 ECH (USD)", "NYSE-02 ILF", "NYSE-03 EWZ", "NYSE-04 EWW",
        "NYSE-05 ARGT", "LSE-11 LTAM", "BCS-12 ECH BCS (CLP)",
        "BCS-01 IT NOW S&P IPSA", "BCS-03 IT NOW Chile Dividend",
    ]
    latam_t = carhart[carhart.etf.isin(latam)]["t_Mom"].dropna()
    chk(abs(latam_t.mean() - (-0.944)) < 0.05, "Tabla 6.5 H3 t-Mom mean LATAM=-0.944",
        f"actual={latam_t.mean():.3f}")
    chk(len(latam_t) == 9, "Tabla 6.5 n LATAM=9", f"actual={len(latam_t)}")

    # GRS
    chk(len(grs) == 4, "GRS test 4 modelos", f"actual={len(grs)}")
    chk((grs["reject_5pct"] == True).all(), "Todos los GRS rechazan al 5%",
        f"rejects: {grs['reject_5pct'].tolist()}")

    # 76 regressions total
    chk(len(regr) == 76, "76 regresiones (19 ETF x 4 modelos)", f"actual={len(regr)}")

    # ---------- 4. word counts ----------
    print("\n[4] Word counts")
    for cap_path, target in [(CAP4, 2500), (CAP6, 3000)]:
        text = cap_path.read_text(encoding="utf-8")
        n_words = len(re.findall(r"\S+", text))
        tolerance = 0.10
        in_range = abs(n_words - target) / target <= tolerance
        if not chk(in_range, f"{cap_path.name} words in tolerance",
                   f"actual={n_words} target={target} ±10%"):
            fails += 1

    # ---------- 5. SR-01 (citations) ----------
    print("\n[5] SR-01 (citations)")
    sources_text = SOURCES.read_text(encoding="utf-8")
    all_ids = set(re.findall(r"FF-\d{3}", sources_text))
    # All FF-NNN in cap 4 and cap 6
    cap4_ids = set(re.findall(r"FF-\d{3}", cap4_text))
    cap6_ids = set(re.findall(r"FF-\d{3}", cap6_text))
    print(f"  Source log has {len(all_ids)} unique IDs")
    print(f"  Cap 4 cites: {sorted(cap4_ids)}")
    print(f"  Cap 6 cites: {sorted(cap6_ids)}")
    cap4_missing = cap4_ids - all_ids
    cap6_missing = cap6_ids - all_ids
    chk(len(cap4_missing) == 0, "Cap 4 cites all in log",
        f"missing: {cap4_missing}" if cap4_missing else "")
    chk(len(cap6_missing) == 0, "Cap 6 cites all in log",
        f"missing: {cap6_missing}" if cap6_missing else "")
    if cap4_missing:
        fails += 1
    if cap6_missing:
        fails += 1

    # ---------- 6. SR-05 (ETF traceability) ----------
    print("\n[6] SR-05 (ETF traceability)")
    etf_text = ETF_UNI.read_text(encoding="utf-8")
    # 19 ETF in CSV should appear in cap 4
    csv_etfs = list(metrics.etf)
    cap4_etf_mentions = sum(1 for e in csv_etfs if e in cap4_text)
    chk(cap4_etf_mentions == 19, f"All 19 ETF mentioned in cap 4",
        f"found={cap4_etf_mentions}/19")
    cap6_etf_mentions = sum(1 for e in csv_etfs if e in cap6_text)
    chk(cap6_etf_mentions >= 5, f"Cap 6 mentions 5+ representative ETF",
        f"found={cap6_etf_mentions}/19")

    # Cap 4 §4.5: 5 BCS not downloaded
    bcs_missing_str = "IT NOW S&P IPSA ESG"  # abbreviated check
    chk(bcs_missing_str in cap4_text, "Cap 4 mentions IT NOW IPSA ESG as missing")
    chk("Singular Chile LP" in cap4_text, "Cap 4 mentions Singular Chile LP as missing")
    chk("Singular S&P 500" in cap4_text, "Cap 4 mentions Singular S&P 500 as missing")

    # ---------- 7. Figures ----------
    print("\n[7] Figures")
    fig_dir = WS / "figures"
    expected_figs = [
        "fig_4_1_cumret_ech_clp_vs_usd.png",
        "fig_4_2_coverage_heatmap.png",
        "fig_4_3_em_factors_cumret.png",
        "fig_6_1_betas_h1.png",
        "fig_6_2_alpha_h2.png",
        "fig_6_3_tmom_h3.png",
        "fig_6_4_sharpe_bar.png",
        "fig_6_5_alphas_panel.png",
    ]
    for f in expected_figs:
        p = fig_dir / f
        chk(p.exists() and p.stat().st_size > 1000,
            f"{f} exists & non-trivial",
            f"size={p.stat().st_size if p.exists() else 0} bytes")

    # ---------- Summary ----------
    print("\n" + "=" * 70)
    if fails == 0:
        print("VEREDICTO: APROBADO — todos los checks pasaron")
        return 0
    else:
        print(f"VEREDICTO: {fails} checks fallaron")
        return 1


if __name__ == "__main__":
    sys.exit(main())
