"""Debug GRS CAPM shape issue."""
import numpy as np
import pandas as pd
em = pd.read_csv(
    r"C:\\Workspace\\Fama-French\working\data\processed\em_factors.csv",
    index_col=0, parse_dates=True,
)
etf = pd.read_csv(
    r"C:\\Workspace\\Fama-French\working\data\processed\etf_returns_wide.csv",
    index_col=0, parse_dates=True,
)
em.index = em.index.to_period("M").to_timestamp("M")
etf.index = etf.index.to_period("M").to_timestamp("M")
common = em.index.intersection(etf.index)
em = em.loc[common]
etf = etf.loc[common]
rf = em["RF"]
Y_full = (etf.sub(rf, axis=0)) * 100.0
valid_etfs = Y_full.columns[Y_full.notna().sum() >= 36]
Y = Y_full[valid_etfs].dropna()
X = em[["Mkt-RF"]].loc[Y.index].dropna()
Y = Y.loc[X.index]
T, N = Y.shape
K = 1
print(f"T={T}, N={N}, K={K}")
print(f"X.shape={X.shape}, Y.shape={Y.shape}")
Omega = np.cov(X.values, rowvar=False, ddof=1)
print(f"Omega.shape={Omega.shape}, Omega={Omega}")
print(f"Omega.ndim={Omega.ndim}")
try:
    Omega_inv = np.linalg.pinv(Omega)
    print(f"Omega_inv.shape={Omega_inv.shape}")
except Exception as e:
    print(f"pinv error: {e}")

mu_f = X.mean().values
print(f"mu_f.shape={mu_f.shape}")
print(f"mu_f @ Omega_inv @ mu_f = {mu_f @ Omega_inv @ mu_f}")
print(f"1 + ... = {1.0 + mu_f @ Omega_inv @ mu_f}")
