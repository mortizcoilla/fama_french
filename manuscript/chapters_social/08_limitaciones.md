# Capítulo 8 — Limitaciones, Extensiones y Robustez Cambiaria

## 8.1 Limitaciones de los datos

- **Cobertura BCS incompleta:** 5 de 12 ETF BCS no descargables de
  Yahoo (IT NOW IPSA ESG, Singular Chile LP/CP/CP-USD, Singular S&P
  500).
- **Series BCS cortas:** 52–156 meses vs 198 para NYSE/LSE. Sesgo
  potencial hacia el ciclo 2016–2026.
- **Moneda mixta:** USD/GBX (NYSE/LSE) vs CLP (BCS).

## 8.2 Limitaciones metodológicas

- **GMM exactamente identificado** (FF5F: K+1 params, K+1 momentos) →
  GMM = OLS, J-test degenerado.
- **H2 reformulada** operacionalmente: en lugar de pre vs post
  listing, se testea BCS vs NYSE/LSE en alpha FF5F.
- **H3 con potencia baja** (n=9 LATAM), explica p marginal.

## 8.3 Limitaciones de las hipótesis

- H1 omite la dimensión cambiaria (se aborda en §8.4).
- H2 depende de la definición de "smart beta".
- H3 no controla costes de transacción.

## 8.4 Robustez cambiaria post-hoc (v1.1)

**Motivación.** Yahoo Finance devuelve datos corruptos para ECH.SN
(cross-listing del ECH en BCS en CLP). Se usa **IT NOW IPSA-CLP** como
proxy de la exposición a equity chilena en CLP.

**Conversión cambiaria.** $r_{IT\text{-}NOW\text{-}IPSA\text{-}USD} =
r_{IT\text{-}NOW\text{-}IPSA}^{CLP} + r_{USDCLP}$ [FF-048]. La serie
USDCLP va de 514 CLP/USD (ene 2010) a 925 CLP/USD (jul 2026), una
depreciación acumulada del peso de ~80%.

| ETF | Modelo | α (%/año) | β(Mkt-RF) | R² |
|-----|--------|-----------|-----------|----|
| ECH-USD | FF3F | -6,87 | 0,99 | 0,45 |
| ECH-USD | FF5F | -5,93 | 1,13 | 0,51 |
| IT NOW IPSA (CLP) | FF3F | -1,11 | 0,59 | 0,34 |
| IT NOW IPSA (CLP) | FF5F | -0,50 | 0,65 | 0,37 |
| IT NOW IPSA (USD-equiv) | FF3F | **+8,20** | 0,11 | 0,04 |
| IT NOW IPSA (USD-equiv) | FF5F | **+9,01** | 0,12 | 0,04 |

**Lectura.** El diferencial de $\beta$ Mkt-RF entre BCS (IT NOW IPSA
USD-equiv, 0,11) y NYSE/LSE (ECH-USD, 1,13) **se mantiene en USD**
(≈ 1,01). **La H1 sobrevive el test de robustez cambiaria**: no es un
artefacto de la moneda de cotización. El **FIG 8.1** muestra las
trayectorias de retorno acumulado.

## 8.5 Extensiones futuras

1. Aumentar la cobertura BCS a 12 ETF (Bloomberg / scraping BCS).
2. Replicar la metodología de Huang-Song-Xiang con datos pre-listing.
3. GMM sobre-identificado con VIX / term spread como instrumentos.
4. Panel dinámico con rolling-window betas (36 meses).
5. Replicar §8.4 con ECH-CLP de fuente limpia (Boletín BCS).
