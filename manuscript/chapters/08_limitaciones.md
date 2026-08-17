# Capítulo 8 — Limitaciones y Extensiones Futuras

## 8.1 Limitaciones de los datos

La limitación dominante de la tesis es la **cobertura incompleta del universo
BCS original**. De los 12 ETF BCS identificados en el ciclo 1 (ver
`etf_universe.md`), 5 no pudieron descargarse de Yahoo Finance: IT NOW S&P
IPSA ESG (BCS-02), Singular Chile LP (BCS-05), Singular Chile CP (BCS-06),
Singular Chile CP USD (BCS-07), y Singular S&P 500 (BCS-09). El universo
efectivo de 19 ETF (12 NYSE/LSE + 7 BCS) sigue siendo el más amplio posible
con datos públicos, pero la asimetría entre grupos (12 vs 7) reduce la
potencia estadística de las pruebas de diferencia de medias (H1, H2).

Una segunda limitación es la **longitud de las series BCS**. El ETF más
antiguo de BCS (CFMITNIPSA.SN, IT NOW S&P IPSA) data de agosto 2013; los
productos activos de Singular AM (CFIETFCD, CFIETFCC, CFIETFGE) datan de
2019; Singular NASDAQ 100 de octubre 2021. Esto significa que las series
BCS no cubren los ciclos completos de 2010-2013 (post-crisis subprime) ni
2014-2015 (corrección del EM), lo que podría sesgar las estimaciones de
alpha y beta hacia el ciclo 2016-2026 (positivo para EM).

Una tercera limitación es la **moneda de cotización mixta**. Los ETF
NYSE/LSE están en USD/GBX y los BCS en CLP. La tesis trabaja las betas en
moneda nativa (que es la exposición realizada del inversionista local) y
cuantifica explícitamente el componente de denominación del diferencial
(§6.3.1 y §8.4): ~62% del diferencial bruto de betas de la H1 es
denominación cambiaria, no jurisdicción. La descomposición está
implementada en `data/processed/currency/beta_currency_decomposition.csv`.

Una cuarta limitación es la **microestructura de los precios BCS**
(documentada en `data/processed/data_quality.csv`). BCS-12 ECH-CLP tiene
18% de retornos mensuales exactamente cero (precios stale), lo que sesga
su beta sincrónica hacia cero — corregido con betas de Dimson en §6.3.1.
BCS-03 IT NOW Chile Dividend y BCS-04 Singular Chile Corp exhiben
volatilidades anuales de 1,1% y 4,0%, incompatibles con equity (precios
tipo NAV casi estables), y BCS-11 Singular Global Corp es renta fija
(β Mkt-RF = −0,32). Estos cuatro casos se mantienen por completitud del
universo, pero sus coeficientes no son comparables con los de un ETF de
equity líquido; los promedios de grupo en H1/H2 los incluyen y deben
leerse con esa advertencia.

## 8.2 Limitaciones metodológicas

Tres limitaciones metodológicas afectan a las inferencias:

**Tamaño muestral y potencia.** Con T=198 meses para los ETF NYSE/LSE
antiguos pero T=50-167 para los BCS nuevos, la potencia de los contrastes
H1-H3 es asimétrica. La H1 (Welch t-test con n=7 BCS, n=12 NYSE/LSE)
tiene potencia aceptable y su resultado Mkt-RF sobrevive tanto la
corrección de Holm como el bootstrap de bloques (IC 95% [0,582; 0,874]).
La H2 (Welch sobre alphas FF5F) tiene potencia débil dado el spread de
alphas en BCS y, con la RF coherente, resulta no concluyente (p=0,226).
La H3 (one-sample t-test sobre t-stats, n=9 LATAM) rechaza al 5% sin
corrección (p=0,0103) pero **no sobrevive** la corrección de Holm
(umbral 0,0100) ni el bootstrap de bloques (IC 95% [−2,125; +0,547]
incluye el cero): la evidencia de anti-momentum queda en el terreno de
lo sugerente. La expansión a 19 ETF diluye la significancia (p=0,136).
Una extensión natural es contrastar H3 con datos pre-2010 usando
retornos totales de índices broad (IPSA, IGPA) en lugar de ETF
específicos, aunque esto sacrifica la especificidad de los productos.

**Reformulación de H2.** Como se discutió en §7.4, la H2 original
(alphas erosionados post-listing) requiere datos de pre-listing vs
post-listing por ETF, que no están disponibles. La reformulación a
"alpha FF5F BCS < alpha FF5F NYSE/LSE" es operativa pero pierde la
esencia del paper original. Una extensión natural es construir una base
de datos de precios de los subyacentes de los ETF BCS (índices S&P/CLX
IPSA, S&P/CLX Chile Dividend, índices de bonos) desde su fecha de inicio
y comparar el alpha pre-listing con el post-listing, replicando
directamente la metodología de Huang-Song-Xiang (2024) [FF-010].

**Corrección por multiple testing (aplicada en el cycle 7).** El plan de
contrastes de la tesis ejecuta una familia de 6 tests paramétricos (H1
sobre 3 factores, H2, H3 LATAM, H3 ALL). La corrección secuencial de
**Holm** está ahora integrada en el pipeline (`h1_h2_h3_tests.csv`,
columna `holm_reject_5pct`). Resultados: **H1 Mkt-RF (p=0,0008) es el
único contraste que sobrevive Holm al 5%**; H1 SMB (p=0,0135 vs umbral
0,0125) y H3 LATAM (p=0,0103 vs umbral 0,0100) quedan al borde pero fuera;
H1 HML, H2 y H3 ALL no son significativos ni sin corrección. Esta nota
disciplina la lectura del capítulo 6: la inferencia fuerte de la tesis es
H1 Mkt-RF; el resto son patrones direccionales con apoyo parcial.

**GMM exactamente identificado.** El sistema FF5F (K+1=6 parámetros, K+1=6
condiciones de momento) con factores como sus propios instrumentos es
exactamente identificado, lo que hace que GMM = OLS y el J-test de
Hansen-Sargan sea degenerado (J ≡ 0). Para un GMM genuinamente
sobre-identificado se necesitan instrumentos extra. Las opciones
naturales son: (a) rezagos de los factores (Lagged Mkt-RF, Lagged SMB, etc.),
que actúan como instrumentos válidos bajo la hipótesis de no-autocorrelación
serial; (b) variables macro globales (VIX, term spread, TED spread), que
afectan al riesgo sistémico pero no al retorno idiosincrático del ETF en
el mismo período. Esta extensión dotaría a la tesis de un test de
sobre-identificación interpretable.

## 8.3 Limitaciones de las hipótesis

**H1 omite la dimensión cambiaria.** La H1 testea exposiciones factoriales
(Mkt-RF, SMB, HML) en betas, no en retornos en nivel. Esto es metodológicamente
correcto (las betas son comparables transversalmente) pero deja sin
responder la pregunta más práctica para un inversionista chileno: **¿cuál
de los dos listings (CLP vs USD) entrega mayor retorno esperado ajustado
por riesgo?** Un test natural es comparar los retornos ex-post de ECH-CLP
vs ECH-USD en una ventana comparable, ajustando por tipo de cambio. La
literatura de home bias y currency hedging (e.g., Campbell-Sercu-Sankar
2004) tiene modelos explícitos para esta decisión. Esta pregunta se
responde empíricamente en §8.4 (Robustez cambiaria post-hoc).

**H2 depende de la definición de "smart beta".** En la tesis, "smart beta"
se operacionaliza como ETF con subyacente no cap-weighted, lo que incluye
los productos activos de Singular AM. Pero la definición canónica de smart
beta (Arnott-Hsu-Moore 2005 [FF-036], Asness-Moskowitz-Pedersen 2013
[FF-037]) se refiere a estrategias sistemáticas no cap-weighted, no a
gestión activa. Los ETF Singular Chile Corp, Singular Global Equities, etc.
son productos de gestión activa, no smart beta en sentido estricto. Una
extensión natural es refinar la H2 testeando solamente ETF con subyacente
smart beta (S&P Low Vol, MSCI Minimum Volatility, MSCI Risk Weighted,
etc.), que están en el NYSE/LSE pero no en BCS.

**H3 no controla por costes de transacción.** La evidencia de anti-momentum
en LATAM (significativa al 5% sin corrección, pero no robusta a Holm ni al
bootstrap de bloques, §6.5) no incorpora costes de transacción. Como
documentan Novy-Marx-Velikov (2016) [FF-040], el momentum tiene turnover
cercano al 100% mensual, y los costos de implementación en ETF LatAm
ilíquidos son sustanciales. Si el β(Mom) agregado es efectivamente negativo
en retornos brutos, el anti-momentum **se amplificaría** con costes, no se
debilitaría. Una extensión es repetir la H3 con retornos netos de un TER
asumido (e.g., 0,5% anual) y un slippage estimado de 50 bps por rebalanceo.

## 8.4 Robustez cambiaria post-hoc (ECH-CLP vs ECH-USD) — corregida en el cycle 7

**Motivación.** La H1 de la tesis testea diferencial jurisdiccional en
betas (no retornos en nivel) precisamente para evitar el confound del
tipo de cambio. Este addendum cierra la pregunta práctica que §8.3
planteó: **¿cómo se compara el retorno en USD de un ETF de equity
chilena cotizado en CLP (BCS) vs uno cotizado en USD (NYSE)?**

**Corrección del cycle 7 (crítica).** Versiones anteriores de este
addendum convertían los retornos a USD con la fórmula
`r_USD = r_CLP + r_USDCLP`. Esa fórmula tiene **el signo invertido**:
USDCLP cotiza CLP por USD, de modo que cuando el peso se deprecia
(USDCLP sube), el inversionista en USD **pierde**, no gana. La fórmula
correcta es:

```
r_USD = (1 + r_CLP) / (1 + r_USDCLP) − 1   ≈   r_CLP − r_USDCLP
```

El error tenía dos consecuencias graves: (i) fabricaba un retorno
USD-equivalente (1,04%/mes) **mayor** que el retorno en CLP (0,58%/mes)
en un período con ~81% de depreciación acumulada del peso — una
imposibilidad económica que el propio texto describía sin notar la
contradicción — y (ii) concluía que "la H1 sobrevive el test cambiario",
cuando el resultado correcto es el opuesto. Esta sección está reescrita
con la fórmula correcta.

**Limitación de datos reconocida.** Yahoo Finance devuelve datos corruptos
para el ticker ECH.SN (cross-listing del ECH en BCS en CLP): los precios
que entrega son los precios en USD etiquetados como CLP, no los precios
reales del listing CLP. Por tanto, para esta robustez se usa **BCS-01 IT
NOW IPSA (CFMITNIPSA.SN)** como proxy de la exposición a equity chilena
en CLP, con la advertencia de que IT NOW IPSA replica el S&P/CLX IPSA
(top 30 Chile) y no el MSCI Chile IMI 25/50 que replica ECH. La
diferencia de índice introduce ruido, pero la pregunta del addendum
(dimensión cambiaria) se puede responder con este proxy.

**Conversión cambiaria.** El retorno mensual en USD del IT NOW IPSA-CLP
es `r_USD = (1 + r_CLP)/(1 + r_USDCLP) − 1`, donde USDCLP se obtiene de
Yahoo Finance (CLP=X) [FF-048] y se documenta en
`data/processed/usdclp_returns.csv`. La serie de tipo de cambio va
de 514 CLP/USD (enero 2010) a 925 CLP/USD (julio 2026), una
depreciación acumulada del peso de ~81% en el período.

**Estadísticas descriptivas (%/mes, n=154).**

| Serie | Media | Std | n |
|-------|-------|-----|---|
| ECH-USD (NYSE, USD) | 0,38 | 7,18 | 154 |
| IT NOW IPSA (BCS, CLP nativo) | 0,58 | 4,92 | 154 |
| IT NOW IPSA (BCS, USD-equivalente) | **0,34** | 4,86 | 154 |

**Lectura inmediata.** El retorno en CLP de IT NOW IPSA es 0,58%/mes
(≈ 7,0%/año), superior al de ECH-USD (0,38%/mes, 4,5%/año). Al
convertir correctamente a USD, IT NOW IPSA cae a 0,34%/mes (≈ 4,1%/año):
**la totalidad de la ventaja en CLP se cancela con la depreciación del
peso**, y el retorno en USD queda ligeramente por debajo del de ECH-USD,
como debe ser en dos vehículos sobre equity chilena.

**Regresiones FF3F y FF5F (n=154, RF coherente por jurisdicción).**

| ETF | Modelo | α (%/año) | α t | α p | β(Mkt-RF) | R² |
|-----|--------|-----------|-----|-----|-----------|----|
| ECH-USD | FF3F | −6,87 | −1,60 | 0,109 | 0,993 | 0,454 |
| ECH-USD | FF5F | −5,93 | −1,25 | 0,210 | 1,127 | 0,505 |
| IT NOW IPSA (CLP) | FF3F | −3,42 | −1,05 | 0,292 | 0,588 | 0,343 |
| IT NOW IPSA (CLP) | FF5F | −2,82 | −0,85 | 0,396 | 0,655 | 0,371 |
| IT NOW IPSA (USD-equiv) | FF3F | −7,71 | −1,82 | 0,068 | **1,040** | 0,470 |
| IT NOW IPSA (USD-equiv) | FF5F | −7,26 | −1,55 | 0,121 | 1,168 | 0,512 |

**Lectura económica:**

- Convertido correctamente a USD, la beta Mkt-RF de IT NOW IPSA sube de
  0,588 a **1,040**, estadísticamente indistinguible de la de ECH-USD
  (0,993). El alpha USD-equivalente (−7,7%/año) es prácticamente igual
  al de ECH-USD (−6,9%/año). En la misma moneda, los dos vehículos son
  el mismo riesgo.
- **El diferencial de betas del par controlado por subyacente es un
  artefacto de denominación cambiaria, no jurisdiccional.** Este es el
  resultado opuesto al de la versión anterior de este addendum, y es el
  que sostiene la descomposición de la H1 en §6.3.1: ~62% del
  diferencial bruto es denominación y el resto es microestructura
  (trading no sincrónico, documentado con betas de Dimson).
- **Implicación para inversionista:** si la moneda de su pasivo es CLP,
  el listing en BCS ofrece protección cambiaria implícita (su beta
  realizada en pesos es ~0,24, §6.3); si su numéraire es USD, ambos
  listings entregan el mismo perfil de riesgo y la elección se reduce a
  costos, liquidez y acceso.

**Robustez de la H1 — conclusión corregida.** La H1 **no** sobrevive el
test cambiario en el par controlado: en USD, el diferencial de beta
desaparece (1,040 vs 0,993). Lo que sobrevive es la H1 *en moneda
nativa* — que es la exposición efectivamente realizada por un
inversionista cuyo numéraire es el peso — y su descomposición en
denominación (~62%) y microestructura (~38%). La lectura honesta es que
"el factor que divide a Chile" es, en primer lugar, **el propio peso**.

**Archivos generados (verificables en `data/processed/` y `figures/`):**

- `data/processed/currency/ech_currency_regressions.csv` — 12 regresiones (3 series × 4 modelos)
- `data/processed/currency/beta_currency_decomposition.csv` — descomposición para los 7 BCS
- `data/processed/usdclp_levels.csv` — niveles close mensual CLP/USD [FF-048]
- `data/processed/usdclp_returns.csv` — retornos mensuales CLP/USD [FF-048]
- `figures/` (Figura 8.4 comparativa) — ver apéndice de figuras
- `scripts/17_corrections_cycle7.py` — script reproducible (§8)

**Próximo paso (aún abierto):** Replicar este addendum con un proxy de
ECH en CLP de fuente limpia (Bloomberg/Refinitiv o scraping del Boletín
BCS), para eliminar la diferencia de subyacente (IPSA vs MSCI Chile IMI
25/50) que es la principal fuente de ruido en esta comparación.

**Citas de este addendum:** [FF-005, FF-048].

## 8.5 Extensiones futuras

Las extensiones más naturales de la tesis, ordenadas por impacto esperado:

**1. Aumentar la cobertura BCS a 12 ETF.** Vía (a) Bloomberg/Refinitiv (no
disponible en este entorno), (b) scraping directo del Boletín Bursátil BCS
diario con un parser que extraiga precio de cierre y volumen, (c)
solicitud directa a Itaú AGF y Singular AM. Esta extensión es la más
importante porque elimina la asimetría de potencia del análisis.

**2. Replicar la metodología de Huang-Song-Xiang (2024) en BCS.** Construir
una base de datos de subyacentes de los ETF BCS pre-listing y testear
directamente si el alpha de los subyacentes cayó después del lanzamiento
del ETF. Esta es la extensión natural de la H2 y la contribución más
publicable.

**3. Ampliar la muestra hacia atrás con índices broad.** Usar retornos
totales de los índices subyacentes (IPSA, IGPA, S&P/CLX Chile Dividend)
desde su fecha de inicio histórica (IPSA desde 1977) como proxy para ETF
ilíquidos antiguos. Esto permite aumentar T sin sacrificar la cobertura
BCS, a costa de introducir un sesgo de medición (el índice subyacente
no tiene costos de fondo ni slippage).

**4. GMM sobre-identificado con instrumentos macro.** Agregar VIX, term
spread y TED spread como instrumentos adicionales, y reportar el
J-test de Hansen. Esta extensión es estándar en la literatura de EM
asset pricing (Bekaert-Harvey-Lundblad 2007 [FF-028]).

**5. Panel dinámico con rolling-window betas.** Estimar betas FF5F en una
ventana móvil de 36 meses y analizar la estabilidad temporal de las
exposiciones factoriales. Esto conecta la tesis con la literatura de
instability of factor loadings (e.g., Ang-Hodrick-Xing-Zhang 2006).

**6. Robustez cambiaria con ECH en CLP de fuente limpia.** Replicar §8.4
con un proxy de ECH en CLP desde Bloomberg/Refinitiv o el Boletín BCS,
para eliminar la diferencia de subyacente (IPSA vs MSCI Chile IMI 25/50)
que es la principal fuente de ruido en la comparación actual. La pregunta
queda metodológicamente respondida en §8.4, pero falta el test limpio
del mismo subyacente en ambas monedas.

## 8.6 Notas de capítulo

- **Citas:** [FF-005, FF-010, FF-028, FF-036, FF-037, FF-040, FF-048]
- **Coherencia con caps 6 y 7:** todas las limitaciones referenciadas se
  derivan de los resultados discutidos en cap 6 y la reflexión en cap 7.
- **Coherencia con cap 9:** las extensiones 1, 2 y 4 son las que la
  conclusión prioriza como continuación natural de la tesis; la
  extensión 6 (robustez cambiaria con ECH-CLP limpio) es la más cercana
  en el tiempo.
