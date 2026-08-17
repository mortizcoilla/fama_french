# Capítulo 4 — Datos y Universo de ETF

**Universo de 19 ETF** (12 NYSE/LSE + 7 BCS), 198 meses (ene 2010 –
jul 2026). Frecuencia mensual agregada desde datos diarios. Criterios
de selección: foco Chile (≥ 50% exposición a activos chilenos o LATAM
heavy), AUM mínimo, ≥ 5 años de historia disponible.

| Grupo | ETF representativos | Foco | Tamaño BCS/NYSE |
|-------|---------------------|-------|-----------------|
| BCS-01 | CFMITNIPSA.SN (IT NOW S&P IPSA) | IPSA top 30 | 7 |
| BCS-03/04/08/10/11/12 | CFIETFCD, CFIETFCC, CFIETFGE, CFINASDAQ, CFIGC, ECH.SN | Chile / Global | (mismo BCS) |
| NYSE-01 a NYSE-10 | ECH, ILF, EWZ, EWW, ARGT, EEM, VWO, IEMG, FRDM, EMXC | LatAm / EM | 10 |
| LSE-11/12 | LTAM.L, EIMI.L | LatAm / EM | 2 |

Cinco ETF BCS no se pudieron descargar de Yahoo Finance (IT NOW S&P IPSA
ESG, Singular Chile LP/CP/CP-USD, Singular S&P 500). El universo
efectivo de **19 ETF** es el máximo posible con datos públicos.

**Factores.** Kenneth French Data Library [FF-011] provee el **Emerging
Markets 5-Factor** (Mkt-RF, SMB, HML, RMW, CMA) y el **EM Momentum
Factor** (UMD). Cobertura 1989-2026 (444 meses). Ver **FIG 4.1** abajo
para los retornos acumulados de los factores EM.

**Precios BCS y NYSE/LSE.** Yahoo Finance vía `yfinance`. Splits y
dividendos manejados por `auto_adjust=True`. Datos faltantes: forward-fill
limitado (sólo gaps de 1-2 días, no estructurales).

**Limpieza.** Winsorización 1%/99% en retornos extremos. Test de
estacionariedad ADF sobre residuos (no reportado en este digest, ver
cap 4 académico).
