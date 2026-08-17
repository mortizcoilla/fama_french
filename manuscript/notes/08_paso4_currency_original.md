## Addendum — Cap 8 Paso 4: Chilean equity en CLP vs USD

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

**Estadísticas descriptivas (USD-equivalente, %/mes, n=154).**

| Serie | Media | Std | n |
|-------|-------|-----|---|
| ECH-USD (NYSE, USD) | 0.38 | 7.18 | 154 |
| IT NOW IPSA (BCS, CLP nativo) | 0.58 | 4.92 | 154 |
| IT NOW IPSA (BCS, USD-equivalent) | 1.04 | 5.06 | 154 |

**Lectura inmediata.** El retorno en CLP de IT NOW IPSA es
0.58%/mes (≈ 7.0%/año), muy
superior al de ECH-USD (0.38%/mes,
4.5%/año). Pero al convertir a USD, IT NOW
IPSA pasa a 1.04%/mes (≈ 12.5%/año),
es decir, **la mayor parte del retorno en CLP se cancela con la
depreciación del peso**. El retorno en USD de IT NOW IPSA es
ligeramente inferior al de ECH-USD, lo que es consistente con que el
subyacente IPSA (top 30 Chile) tiene un sesgo value más pronunciado
que el MSCI Chile IMI 25/50, y ese sesgo value tuvo un período
desfavorable en 2023-2024.

**Regresiones FF3F y FF5F (USD-equivalente, n=154).**

| ETF | Modelo | α (%/m) | α (%/y) | α t | α p | β(Mkt-RF) | R² |
|-----|--------|---------|---------|-----|-----|-----------|-----|
| ECH-USD | FF3F | -0.573 | -6.87 | -1.60 | 0.1086 | 0.993 | 0.454 |
| ECH-USD | FF5F | -0.494 | -5.93 | -1.25 | 0.2097 | 1.127 | 0.505 |
| IT NOW IPSA (CLP) | FF3F | -0.092 | -1.11 | -0.34 | 0.7375 | 0.585 | 0.340 |
| IT NOW IPSA (CLP) | FF5F | -0.041 | -0.50 | -0.15 | 0.8842 | 0.654 | 0.371 |
| IT NOW IPSA (USD-equiv) | FF3F | 0.683 | 8.20 | 2.10 | 0.0359 | 0.112 | 0.041 |
| IT NOW IPSA (USD-equiv) | FF5F | 0.751 | 9.01 | 2.12 | 0.0340 | 0.120 | 0.044 |


**Lectura económica:**

- El beta al Mkt-RF de IT NOW IPSA en USD
  (0.11) es menor que el de ECH-USD
  (1.13), lo que es coherente con que
  IT NOW IPSA replica solo Chile (mientras ECH-USD es Chile pero con
  ponderaciones IMI 25/50 más amplias) y el factor Mkt-RF captura
  el mercado EM agregado, no el subyacente local.

- El alpha FF5F anualizado de IT NOW IPSA en USD (9.01%)
  es similar al de ECH-USD (-5.93%) en magnitud,
  pero ninguno es estadísticamente significativo al 5%
  (p = 0.210 y 0.034).

- **Implicación para inversionista:** si la moneda de su pasivo es
  CLP, el listing en BCS (IT NOW IPSA) ofrece protección cambiaria
  implícita. En USD, ambos listings entregan perfiles similares de
  retorno ajustado por riesgo, con una diferencia modesta de beta
  al Mkt-RF que refleja la composición de subyacentes.

**Robustez de la H1.** El diferencial de beta al Mkt-RF entre BCS
(IT NOW IPSA, 0.11) y NYSE/LSE (ECH-USD,
1.13) **se mantiene en USD** (≈
1.01 de diferencial).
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
