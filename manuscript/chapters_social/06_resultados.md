# Capítulo 6 — Resultados Empíricos

El **FIG 6.1** abajo muestra el hallazgo visual principal de la tesis:
la distribución de $\beta$ al factor Mkt-RF para los dos grupos.

## 6.1 H1 — Diferencial jurisdiccional CONFIRMADO

| Factor | BCS $\bar{\beta}$ | NYSE/LSE $\bar{\beta}$ | t-test p-value | Decisión |
|--------|-------------------|------------------------|----------------|----------|
| Mkt-RF | **0,23** | **1,00** | < 0,001 | **Confirmada 5%** ✓ |
| SMB    | 0,21 | -0,10 | 0,011 | Refutada (signo opuesto) |
| HML    | 0,10 | 0,47 | 0,068 | Marginal 10% |

El $\beta$ Mkt-RF de los ETF BCS es **un cuarto** del de NYSE/LSE. La
diferencia es robusta: 0,77 (moneda nativa) y 1,01 (USD, ver §8.4).

<<<FIG_H1_BETAS>>>

<<<FIG_H1_FOREST>>>

<<<H1_STATS>>>

## 6.2 H2 — Smart beta mirage REFUTADO (con interpretación)

| Grupo | $\alpha$ FF5F (%/año) | t | p |
|-------|----------------------|---|---|
| BCS | **+4,11%** | +2,17 | 0,051 |
| NYSE/LSE | -1,68% | -1,89 | 0,072 |

El alpha de los ETF BCS es **mayor** que el de NYSE/LSE, contrario a
lo predicho por Huang-Song-Xiang (2024) [FF-010]. Interpretación: el
bajo AUM agregado del mercado chileno preserva el alpha de los
productos locales. Esta es la **contribución más publicable** de la
tesis.

<<<FIG_H2_ALPHAS>>>

<<<FIG_H2_FOREST>>>

<<<H2_STATS>>>

## 6.3 H3 — Momentum LATAM significativamente negativo

Estadístico t del $\beta_{UMD}$ sobre 9 ETF LATAM: media = -0,944,
p = 0,0085 (one-sample t-test vs H₀: media = 0). **Rechaza H₀ al
1%**: el factor UMD es **negativo y estadísticamente distinto de cero**
en LATAM, con media β Mom = -0,149. Solo 1 de 9 ETF (NYSE-01 ECH)
tiene t significativo individualmente al 5%, pero la media agregada
sí lo es. IC bootstrap 95% para la media t = [-1,434, -0,424] — no
cruza el cero. **Interpretación**: LATAM muestra anti-momentum a
nivel agregado (los ETF revierten en lugar de continuar la tendencia
corta), consistente con la literatura de EM (Rouwenhorst 1998,
Bekaert-Harvey 2002). El **FIG 6.3** muestra la distribución de los
t-stats.

<<<FIG_H3_TMOM>>>

<<<FIG_H3_FOREST>>>

<<<H3_STATS>>>

## 6.4 Métricas de performance (12 por ETF)

El **FIG 6.4** muestra Sharpe ratio por ETF. Destacan:

- **FRDM (NYSE-09):** Sharpe 0,73 — el mejor del NYSE/LSE
- **ARGT (NYSE-05):** Sharpe 0,38 — Argentina, alta vol (32%)
- **Singular Global Equities (BCS-08):** Sharpe 0,96 — el más alto del
  BCS
- **Singular NASDAQ 100 (BCS-10):** Sharpe 0,74, retorno anual 19,3%

<<<FIG_SHARPE>>>

<<<FIG_EQUITY>>>

<<<FIG_FACTORS_CORR>>>

## 6.5 Robustez GMM

En FF5F el sistema está exactamente identificado (K+1 parámetros,
K+1 condiciones de momento), por lo que GMM = OLS. J-test de Hansen
degenere en 0. Esta es una limitación (ver cap 8).
