# Capítulo 4 — Datos

## 4.1 Universo de ETF y construcción de la muestra

Este capítulo describe la construcción de la base de datos con la que se ejecutan los
tests econométricos de los capítulos 5 y 6. La muestra final combina 19 ETF sobre
Latinoamérica y emergentes: 12 cotizados en plazas internacionales (NYSE Arca y
London Stock Exchange) y 7 cotizados en la Bolsa de Comercio de Santiago (BCS).
La unidad de observación es el retorno mensual total en dólares para los ETF
internacionales y en pesos chilenos para los BCS, todos alineados a fin de mes con
los factores de Kenneth French para mercados emergentes (EM).

La elección del universo se hizo con tres restricciones. Primero, **trazabilidad
operativa**: cada ETF tiene identificador, emisor, fecha de inicio de cotización y
benchmark verificados en fuente primaria (CMF para BCS, iShares/Vanguard/Global X
para NYSE/LSE), según se documenta en `etf_universe.md` y en el log de fuentes.
Segundo, **cobertura temporal**: cada ETF debe tener al menos 36 observaciones
mensuales válidas para entrar a las regresiones. Tercero, **limitación de datos
reconocida**: cinco ETF del universo BCS original (IT NOW S&P IPSA ESG, Singular
Chile LP, Singular Chile CP, Singular Chile CP USD, Singular S&P 500) no pudieron
ser obtenidos de Yahoo Finance porque cotizan en el sistema primario OTC de la
BCS con volumen bajo y no tienen precio histórico descargable por esa vía. Esta
limitación se documenta explícitamente en §4.5 y es una de las restricciones
metodológicas reconocidas de la tesis.

## 4.2 Factores factoriales (Kenneth French Data Library)

Los regresores de los cuatro modelos se obtienen directamente de la *Kenneth R.
French Data Library* (Dartmouth). Se usan los **Emerging Markets 5 Factors** (Mkt-RF,
SMB, HML, RMW, CMA) y el **Emerging Momentum Factor (Mom/WML)**, ambos disponibles
en formato CSV en el sitio oficial de French y citados en el cuerpo de la tesis
como **[FF-011]**. La cobertura de los factores EM incluye Chile explícitamente
dentro del universo de 24 países emergentes (junto con Brasil, México, Argentina,
Colombia y Perú, entre otros), con datos desde julio de 1989 hasta junio de 2026
(444 observaciones mensuales al cierre de este capítulo).

Los factores se descargan en porcentaje mensual, la convención estándar de la
biblioteca de French. Las estadísticas descriptivas se muestran en la Tabla 4.1.
El Mkt-RF medio mensual es 0,69% con desviación estándar 5,91%, valores consistentes
con la literatura de EM (Cakici-Fabozzi-Tan 2013 [FF-030]; Bekaert-Harvey-Lundblad
2007 [FF-028]). El momentum (Mom/WML) tiene media 0,87% mensual y desviación
3,04%, también consistente con la presencia robusta del factor momentum en EM. La
Figura 4.1 muestra la trayectoria acumulada de los seis factores entre julio 1989 y
junio 2026.

**Tabla 4.1 — Estadísticas descriptivas, factores EM (jul-1989 a jun-2026)**

| Factor | Media (%/m) | DE (%/m) | Min | Max | n |
|--------|-------------|----------|------|------|----|
| Mkt-RF | 0,69 | 5,91 | -27,31 | 18,24 | 444 |
| SMB | 0,12 | 2,34 | -8,07 | 8,78 | 444 |
| HML | 0,65 | 2,78 | -14,35 | 15,53 | 444 |
| RMW | 0,24 | 1,77 | -8,93 | 8,30 | 420 |
| CMA | 0,22 | 1,93 | -8,79 | 6,53 | 408 |
| Mom | 0,87 | 3,04 | -14,84 | 12,84 | 438 |
| RF | 0,23 | 0,19 | 0,00 | 0,74 | 444 |

Las series RMW (profitability) y CMA (investment) tienen 24 y 36 observaciones
faltantes al inicio de la muestra (1989-1991), respectivamente, lo que reduce los
n disponibles para los modelos que las incluyen (Carhart 4F y FF5F). La cobertura
de los factores EM explica por qué las regresiones FF5F y Carhart 4F parten de
~1990-1991 y no de 1989, mientras que CAPM y FF3F usan el panel completo.

## 4.3 Precios de ETF: cobertura y construcción de retornos

Los precios de cierre mensuales de los 19 ETF se descargan desde Yahoo Finance con
el paquete `yfinance` de Python, usando la convención de periodicidad mensual
(`interval="1mo"`). Para los 12 ETF NYSE/LSE se usan los tickers principales
(ECH, ILF, EWZ, EWW, ARGT, EEM, VWO, IEMG, FRDM, EMXC, LTAM.L, EIMI.L). Para los 7
BCS se usan los nemotécnicos locales con sufijo `.SN` de Yahoo (CFMITNIPSA.SN,
CFIETFCD.SN, CFIETFCC.SN, CFIETFGE.SN, CFINASDAQ.SN, CFIGC.SN, ECH.SN), cuya
existencia se validó contra el Boletín Bursátil de la BCS del 1 de julio de 2026
(ver §4.5).

Los retornos mensuales se calculan como la variación porcentual del precio de
cierre ajustado (`Adj Close` cuando está disponible, `Close` en otro caso). La
alineación temporal con los factores EM se hace convirtiendo todas las series a
índice de fin de mes (`PeriodIndex("M").to_timestamp("M")`). El tipo de cambio
USD/CLP (`CLP=X` en Yahoo) se descarga adicionalmente para documentar el spread
cambiarío relevante para la H1 (contraste jurisdiccional ECH-CLP vs ECH-USD), y
para la conversión cuando se estime pertinente.

**Tabla 4.2 — Cobertura mensual por ETF**

| Ticker | Nemotécnico Yahoo | n obs | Inicio | Fin |
|--------|-------------------|-------|--------|-----|
| NYSE-01 ECH (USD) | ECH | 198 | 2010-01 | 2026-07 |
| NYSE-02 ILF | ILF | 198 | 2010-01 | 2026-07 |
| NYSE-03 EWZ | EWZ | 198 | 2010-01 | 2026-07 |
| NYSE-04 EWW | EWW | 198 | 2010-01 | 2026-07 |
| NYSE-05 ARGT | ARGT | 184 | 2011-03 | 2026-07 |
| NYSE-06 EEM | EEM | 198 | 2010-01 | 2026-07 |
| NYSE-07 VWO | VWO | 198 | 2010-01 | 2026-07 |
| NYSE-08 IEMG | IEMG | 165 | 2012-10 | 2026-07 |
| NYSE-09 FRDM | FRDM | 85 | 2019-06 | 2026-07 |
| NYSE-10 EMXC | EMXC | 109 | 2017-07 | 2026-07 |
| LSE-11 LTAM | LTAM.L | 198 | 2010-01 | 2026-07 |
| LSE-12 EIMI | EIMI.L | 147 | 2014-05 | 2026-07 |
| BCS-01 IT NOW S&P IPSA | CFMITNIPSA.SN | 156 | 2013-08 | 2026-07 |
| BCS-03 IT NOW Chile Dividend | CFIETFCD.SN | 81 | 2019-11 | 2026-07 |
| BCS-04 Singular Chile Corp | CFIETFCC.SN | 91 | 2019-01 | 2026-07 |
| BCS-08 Singular Global Equities | CFIETFGE.SN | 91 | 2019-01 | 2026-07 |
| BCS-10 Singular NASDAQ 100 | CFINASDAQ.SN | 58 | 2021-10 | 2026-07 |
| BCS-11 Singular Global Corp | CFIGC.SN | 52 | 2022-04 | 2026-07 |
| BCS-12 ECH BCS (CLP) | ECH.SN | 169 | 2010-01 | 2026-07 |

La Figura 4.2 muestra la cobertura mensual como mapa de calor. La estructura es
heterogénea: los ETF NYSE/LSE grandes (ECH, ILF, EWZ, EWW, EEM, VWO, LTAM) tienen
panel completo desde enero 2010, mientras que los productos más nuevos (FRDM desde
2019, EMXC desde 2017, BCS-10 Singular NASDAQ 100 desde 2021) tienen series
cortas. Esto se traduce en una caída del número de ETF en el panel balanceado
cuando se exige intersección estricta de fechas (50 meses para el GRS de CAPM;
para las regresiones individuales cada ETF usa su propia muestra disponible). El
panel global cubre **198 meses comunes** con los factores EM, y la muestra
expandida por ETF tiene **2.765 observaciones válidas** en total.

## 4.4 Tratamiento de datos faltantes y convenciones

La convención adoptada en toda la tesis es trabajar con retornos en **porcentaje
mensual** para que las unidades coincidan con la convención de Kenneth French
(los factores EM están en %/m). Esto implica que la variable dependiente en las
regresiones es `y = (R_etf * 100) - RF` (retorno del ETF en % menos la tasa libre
de riesgo en %), y los regresores son los factores EM en su escala nativa de
%/m. Los coeficientes de pendiente (betas) son entonces adimensionales, en línea
con la interpretación estándar de exposición factorial, y los interceptos (alphas
de Jensen) están en **% por mes**, anualizables con el factor 12 cuando se
reporta en base anual.

No se aplica winsorización a las series de retornos. Los retornos extremos de
EM (la crisis rusa de 1998, el Covid-19 de marzo 2020) son información económica
relevante para el contraste de los modelos factoriales y su remoción alteraría
las pruebas de sobre-reacción y momentum. Tampoco se imputan datos faltantes: la
función `pct_change()` deja `NaN` en el primer mes de cada serie y en los meses
sin datos descargados, y las regresiones usan `dropna()` por par (ETF, modelo).
Esta elección preserva la honestidad temporal: cuando un ETF no cotizó un mes,
ese mes no entra al cómputo de sus betas ni de sus métricas.

Para el tipo de cambio CLP/USD, la serie cubre 199 observaciones mensuales
(2010-01 a 2026-07), con un nivel de cierre a julio 2026 de **925,05 CLP por
USD**. Esta cifra es relevante para la H1: el ETF ECH-CLP en BCS está denominado
en pesos, mientras que ECH-USD en NYSE está en dólares, y las dos series de
retornos no son directamente comparables sin un ajuste cambiario. La
metodología que se adopta en este capítulo es **dejar cada serie en su moneda
nativa** y comparar las exposiciones factoriales (que son comparables
transversalmente) en lugar de los retornos en nivel. Esta decisión se discute en
detalle en el capítulo 5 §5.4.1 al operacionalizar la H1.

## 4.5 Limitaciones de datos y universo final

La limitación más importante de este capítulo es la **cobertura incompleta del
universo BCS original de 12 ETF**. De los 12 ETF BCS identificados en el ciclo 1
de la tesis y documentados en `etf_universe.md`, **5 no pudieron descargarse de
Yahoo Finance**:

| ETF BCS no descargado | Nemotécnico BCS | Nemotécnico Yahoo intentado | Razón |
|------------------------|------------------|-------------------------------|-------|
| BCS-02 IT NOW S&P IPSA ESG | CFMESGIPSA | CFIETFIPSA.SN | No listado en Yahoo |
| BCS-05 Singular Chile LP | CFIETFLP | CFIETFLP.SN | No listado en Yahoo |
| BCS-06 Singular Chile CP | (Singular) | CFIETFRFLP.SN | No listado en Yahoo |
| BCS-07 Singular Chile CP USD | (Singular) | (varios) | No listado en Yahoo |
| BCS-09 Singular S&P 500 | CFIETFUSA | CFIETFUSA.SN | No listado en Yahoo |

La razón común es operativa: estos cinco ETF cotizan en el sistema primario OTC
de la BCS con bajo volumen y sin presencia bursátil continua, por lo que Yahoo
Finance (que replica precios del exchange principal y de feedores como Refinitiv
para LSE/NYSE) no les asigna ticker. El Boletín Bursátil BCS del 1 de julio de
2026 confirma que los nemotécnicos BCS existen (se listan como `CFIETFLP` con
precio de cierre 1.183,50 CLP y `CFIETFUSA` con 1.117,70 CLP), pero la serie
histórica descargable no está disponible en formatos de consumo masivo.

**Implicaciones para la tesis:**

1. El **universo efectivo es 19 ETF (12 NYSE/LSE + 7 BCS)** en lugar de 24. La
   cobertura BCS es del 58% del universo original (7/12), mientras que la NYSE/LSE
   es del 100% (12/12). Esta asimetría es la limitación dominante de la
   estimación.

2. El **contraste H1 (diferencial jurisdiccional) sigue siendo testable** porque
   la BCS-12 ECH-CLP proporciona el par directo con NYSE-01 ECH-USD, mismo
   subyacente (MSCI Chile IMI 25/50), distinta jurisdicción. Esta comparación
   es metodológicamente la más limpia del universo y no se ve afectada por la
   pérdida de los 5 ETF BCS.

3. La **H2 (smart beta mirage)** y la **H3 (momentum en LATAM)** pierden algo de
   potencia estadística al reducirse el grupo BCS, pero las pruebas siguen
   siendo válidas con los 7 ETF BCS disponibles.

4. Para una extensión futura, los 5 ETF faltantes podrían obtenerse vía (a)
   Bloomberg o Refinitiv (no disponibles en este entorno), (b) scraping directo
   de la BCS con un parser del boletín diario, o (c) solicitud directa a las
   administradoras generales de fondos (Itaú AGF, Singular AM).

La Figura 4.3 muestra el retorno acumulado de los seis factores EM para
contextualizar el entorno en que se desenvolvieron los ETF. El factor Mom (momentum)
es el de mayor retorno acumulado en el período, seguido por Mkt-RF, lo que
justifica su inclusión en el modelo Carhart 4F y en el contraste de la H3.

## 4.6 Resumen de archivos generados

La Tabla 4.3 lista los archivos producidos y su propósito. Todos
los archivos están versionados en `data/processed/` (regenerados en el
cycle 7 con el pipeline corregido) y son los inputs
directos del análisis econométrico del capítulo 5 y de los resultados del
capítulo 6.

**Tabla 4.3 — Archivos generados en cycle 3**

| Archivo | Formato | Contenido |
|---------|---------|-----------|
| `em_factors.csv` | CSV | 444 meses de Mkt-RF, SMB, HML, RMW, CMA, RF, Mom |
| `etf_returns_wide.csv` | CSV | 199 meses × 19 ETF, retornos en decimal |
| `etf_returns_long.csv` | CSV | Formato long con columna `etf` y `ret` |
| `usdclp_levels.csv` | CSV | 199 meses, tipo de cambio CLP por USD |
| `usdclp_returns.csv` | CSV | Retorno mensual USD/CLP |
| `regressions/etf_regressions.csv` | CSV | 76 filas (19 ETF × 4 modelos), alphas, betas, t-stats |
| `regressions/regression_diagnostics.csv` | CSV | R², F, Jarque-Bera por regresión |
| `metrics/etf_metrics.csv` | CSV | 12 métricas de performance por ETF |
| `grs_test.csv` | CSV | GRS F-stat y p-value por modelo |
| `h1_h2_h3_tests.csv` | CSV | Tests específicos de las tres hipótesis |
| `gmm/gmm_robustness.csv` | CSV | Estimación GMM (idéntica a OLS por exact-id) |
| `data_dictionary.md` | Markdown | Diccionario auto-generado de campos y unidades |

## 4.7 Notas de capítulo

- **Periodo común:** 198 meses (enero 2010 a junio 2026) para todas las
  regresiones de los ETF; 444 meses (julio 1989 a junio 2026) para análisis de
  los factores EM solos.
- **Fuentes citadas en este capítulo:** **[FF-011]** (Kenneth French Data
  Library); **[FF-005, FF-007, FF-013, FF-030, FF-031, FF-037]** (literatura
  de EM, FF3F/FF5F, momentum, valor).
- **Limitaciones explícitas:** universo BCS 7/12, universo total 19/24; tipo
  de cambio no se incorpora a las regresiones (H1 se testea en betas, no en
  retornos en nivel).
- **Próximo paso:** el capítulo 5 describe la metodología econométrica sobre
  esta base de datos, y el capítulo 6 reporta los resultados.
