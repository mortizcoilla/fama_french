# Capítulo 2 — Marco Teórico

Cinco bloques teóricos mínimos, una fórmula por bloque. La notación
sigue la convención de Fama-French: $R_{i,t}$ retorno del activo $i$
en el mes $t$, $R_{f,t}$ tasa libre de riesgo, $\alpha_i$ el intercepto
y $\beta$ las sensibilidades factoriales.

## 2.1 CAPM (Sharpe 1964, Lintner 1965, Mossin 1966)

$$
R_{i,t} - R_{f,t} = \alpha_i + \beta_{Mkt}(R_{m,t} - R_{f,t}) + \varepsilon_{i,t}
$$

Un solo factor: el premio por riesgo de mercado. La pendiente de la SML
mide el precio del riesgo sistemático [FF-001] [FF-002] [FF-003].

## 2.2 Fama-French 3F (1993)

$$
R_{i,t} - R_{f,t} = \alpha_i + \beta_{Mkt} \cdot Mkt\text{-}RF + \beta_{SMB} \cdot SMB + \beta_{HML} \cdot HML + \varepsilon_{i,t}
$$

$Mkt\text{-}RF$ es el premio de mercado, $SMB$ (small minus big) el
factor tamaño y $HML$ (high minus low) el factor valor [FF-005].

## 2.3 Carhart 4F (1997)

Extiende FF3F con el factor momentum $UMD$ (up minus down) [FF-006]
[FF-013]:

$$
R_{i,t} - R_{f,t} = \alpha + \beta_{Mkt} Mkt\text{-}RF + \beta_{SMB} SMB + \beta_{HML} HML + \beta_{UMD} UMD + \varepsilon_{i,t}
$$

## 2.4 Fama-French 5F (2015)

Añade profitability ($RMW$) y investment ($CMA$) [FF-007]:

$$
R_{i,t} - R_{f,t} = \alpha + \beta_{Mkt} Mkt\text{-}RF + \beta_{SMB} SMB + \beta_{HML} HML + \beta_{RMW} RMW + \beta_{CMA} CMA + \varepsilon_{i,t}
$$

## 2.5 ETF y smart beta

Un ETF replica un índice mediante creación/redención in-kind con
Authorized Participants. El **tracking error** mide la desviación entre
el retorno del ETF y su índice subyacente. "Smart beta" se refiere a
índices no cap-weighted (factor investing) [FF-009] [FF-010] [FF-035]
[FF-037]. La pregunta de Cao/Huang-Song-Xiang: ¿el alpha de los
productos smart beta se erosiona después del listing del ETF?
