"""Agregados para las tablas corregidas del capitulo 6 (cycle 7)."""
import pandas as pd
import numpy as np

r = pd.read_csv("data/processed/regressions/etf_regressions.csv")
r["grp"] = np.where(r.etf.str.startswith("BCS-"), "BCS", "NYSE/LSE")
print("== Tabla 6.1 agregados (medias por grupo/modelo) ==")
for m in ["CAPM", "FF3F", "Carhart4F", "FF5F"]:
    for g in ["BCS", "NYSE/LSE"]:
        s = r[(r.model == m) & (r.grp == g)]
        row = f"{m:9s} {g:8s} n={len(s):2d} alpha={s.alpha_pct_m.mean():+.3f} bMkt={s['beta_Mkt-RF'].mean():.3f}"
        if m != "CAPM":
            row += f" bSMB={s.beta_SMB.mean():+.3f} bHML={s.beta_HML.mean():+.3f}"
        if m == "Carhart4F":
            row += f" bMom={s.beta_Mom.mean():+.3f}"
        row += f" R2={s.R2.mean():.3f}"
        print(row)

print(f"\nJB p<0.001: {(r.JB_p < 0.001).sum()} de {len(r)} regresiones")
print(f"JB p<0.05:  {(r.JB_p < 0.05).sum()} de {len(r)}")

m = pd.read_csv("data/processed/metrics/etf_metrics.csv")
cols = ["etf", "mean_annual_pct", "vol_annual_pct", "sharpe", "sortino",
        "jensen_alpha_annual_pct", "max_drawdown_pct",
        "upside_capture_pct", "downside_capture_pct"]
print("\n== Metricas actualizadas ==")
print(m[cols].to_string(index=False))

# Comparacion old vs new para el resumen cycle 7
old = pd.read_csv("archive/processed_v1_pre_cycle7/regressions/etf_regressions.csv")
old["grp"] = np.where(old.etf.str.startswith("BCS-"), "BCS", "NYSE/LSE")
print("\n== OLD vs NEW: alpha FF5F medio por grupo (%/m y %/ano) ==")
for df, lab in [(old, "OLD"), (r, "NEW")]:
    s = df[df.model == "FF5F"]
    for g in ["BCS", "NYSE/LSE"]:
        a = s[s.grp == g].alpha_pct_m.mean()
        print(f"{lab} {g:8s} {a:+.3f}%/m  {a*12:+.2f}%/ano")
