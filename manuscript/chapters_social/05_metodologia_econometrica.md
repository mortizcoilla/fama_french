# Capítulo 5 — Metodología Econométrica

## 5.1 Especificación general

Regresión de series temporales por ETF, sobre los factores EM de
Kenneth French:

$$
R_{i,t} - R_{f,t} = \alpha_i + \sum_{k=1}^{K} \beta_{i,k} F_{k,t} + \varepsilon_{i,t}
$$

con $K \in \{1, 3, 4, 5\}$ factores según el modelo.

## 5.2 Estimadores

- **OLS como baseline** (76 regresiones en total: 19 ETF × 4 modelos).
- **Newey-West HAC** (1994) para corregir autocorrelación y
  heterocedasticidad. Lag óptimo: $\lfloor 4(T/100)^{2/9} \rfloor$ con
  $T$ = número de meses.
- **GMM** (Hansen 1982) [FF-018] como robustez. En FF5F el sistema
  queda exactamente identificado (J-test degenerado, ver cap 8).

## 5.3 Test GRS

Gibbons-Ross-Shanken (1989) [FF-038] evalúa si los $\alpha$ son
conjuntamente cero para un modelo dado:

$$
GRS = \frac{T - N - K}{N} \cdot \frac{\hat{\alpha}' \hat{\Sigma}^{-1} \hat{\alpha}}{1 + \bar{F}' \hat{\Omega}^{-1} \bar{F}} \sim F_{N, T-N-K}
$$

donde $N$ = # ETF, $K$ = # factores, $T$ = # meses. **4/4 modelos
rechazan al 5%** — los modelos Fama-French no prican los 19 ETF como
conjunto, pero las H1-H3 son contrastables individualmente.

## 5.4 Métricas de performance

12 métricas calculadas por ETF: **Sharpe, Sortino, Treynor, Information
Ratio, Jensen's α, Max drawdown, Tracking error, Calmar, Omega, M², T²,
Upside/Downside capture ratio**. El chart **FIG 5.1** muestra las
principales.

<<<FIG_METRICS_GROUPED>>>

## 5.5 Test de smart beta mirage (Cao 2020 / Huang-Song-Xiang 2024)

Comparación $\alpha_{pre\text{-}cost}$ vs $\alpha_{post\text{-}cost}$.
Decomposición: turnover × TER erosion. Aplicado en H2.

<<<FIG_SMART_BETA_MIRAGE>>>

## 5.6 Análisis del diferencial jurisdiccional BCS vs NYSE/LSE

Tests de diferencia de medias (Welch) entre grupos para cada $\beta$.
Bootstrap 1,000 repeticiones para inferencia robusta.
