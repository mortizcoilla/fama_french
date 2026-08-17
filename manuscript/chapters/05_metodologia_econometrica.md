# Capítulo 5 — Metodología Econométrica

> **Palabras (cuerpo principal):** ~2.500
> **Citas referenciadas (en `sources_log.md`):** FF-005 a FF-009, FF-018,
>   FF-010, FF-014
> **Estado:** Actualizado al pipeline corregido del cycle 7
> (RF homogénea, GRS estándar, Welch + Holm + bootstrap).

---

## 5.1 Especificación general

Sea $R_{i,t}$ el retorno simple del ETF $i$ en el mes $t$, y $R_{f,t}$
la tasa libre de riesgo en CLP (para ETF BCS) o USD (para ETF NYSE/LSE,
ajustada por tipo de cambio). La especificación de series temporales
para cada ETF en cada modelo factorial es:

$$
R_{i,t} - R_{f,t} = \alpha_i + \sum_{k=1}^{K} \beta_{i,k} \, F_{k,t} + \varepsilon_{i,t},
\quad \varepsilon_{i,t} \sim (0, \sigma_i^2),
$$

donde $F_{k,t}$ es el retorno del factor $k$ en el mes $t$ y $K$
varía entre modelos:

- **CAPM** [FF-001]: $K=1$, $F_{1,t} = \text{Mkt-RF}_t$.
- **FF3F** [FF-005]: $K=3$, $F \in \{\text{Mkt-RF}, \text{SMB}, \text{HML}\}$.
- **Carhart 4F** [FF-006]: $K=4$, añade UMD/WML.
- **FF5F** [FF-007]: $K=5$, añade RMW y CMA.

Los factores provienen de la *Emerging Markets 5 Factors* y del
*Emerging Momentum Factor* de la Kenneth R. French Data Library
[FF-011], con cobertura de 24 países emergentes (incluyendo Chile
desde el inicio) y serie disponible desde julio de 1989. La elección
de factores EM por sobre US-FF5F se justifica en el capítulo 2 §2.9:
usar factores US introduciría covarianza espuria entre los
factores y los retornos de los ETF con foco Chile, sesgando
sistemáticamente las betas estimadas y los alphas resultantes.

El parámetro $\alpha_i$ en cada regresión es la **alfa de Jensen**
del ETF $i$ respecto del modelo factorial considerado. Es la
medición clave de *performance* ajustada por riesgo: un alfa
estadísticamente distinto de cero indica que el ETF entrega
retornos anormales positivos o negativos respecto del modelo
nulo. La inferencia sobre $\alpha_i$ y las $\beta_{i,k}$ se
realiza con errores estándar HAC de Newey-West (1987) [FF-008] y se
valida con GMM de Hansen (1982) [FF-018].

La especificación de la regresión se mantiene idéntica a través
de los 19 ETF efectivamente analizados (12 NYSE/LSE + 7 BCS; 5 BCS
adicionales candidatos no fueron descargables desde Yahoo Finance, ver
cap. 4 §4.2), con la siguiente convención de tasas libres de riesgo.
Para los ETF BCS, el retorno libre de riesgo es la **Tasa de Política
Monetaria (TPM) del Banco Central de Chile** — proxy de la tasa de los
depósitos a plazo a 30 días — descargada de la API pública del BCCh
vía mindicador.cl (serie diaria 2010-2026, agregada a fin de mes y
convertida a retorno mensual compuesto; media muestral 0,335%/mes,
`data/raw/macro/tpm_clp_monthly.csv`). Para los ETF NYSE/LSE, es la
tasa de los Treasury Bills estadounidenses (serie RF de la Kenneth
French Data Library). Esta convención por jurisdicción monetaria hace
que los excesos de retorno — y por tanto los alphas — sean comparables
transversalmente bajo paridad cubierta de tasas: un alpha estimado
contra una RF de otra moneda incorpora el diferencial de tasas
CLP-USD (~2-3%/año en la muestra) como si fuera retorno anormal, lo
que contamina cualquier comparación trans-jurisdiccional. (Nota de
versión: esta convención se implementó en el cycle 7; versiones
anteriores descontaban la RF en USD a todos los ETF, lo que inflaba
los alphas BCS. Ver `reviews/cycle_7_corrections.md`.) Segundo, el
benchmark local (IPSA) se usa sólo para los ETF BCS-pesado, mientras
que para los ETF NYSE/LSE se usa su benchmark declarado en la
documentación oficial. Esto preserva la comparabilidad con el
inversionista que efectivamente observa esos benchmarks.

## 5.2 Estimación e inferencia

### 5.2.1 Mínimos cuadrados ordinarios como baseline

Cada regresión se estima primero por OLS. Los coeficientes OLS
sirven como diagnóstico y como baseline para comparar con HAC y
GMM. Bajo los supuestos estándar del CAPM/FF3F/FF5F (asintótica),
OLS es consistente y eficiente. Sin embargo, en series mensuales
de retornos de ETF con foco emergente, la presencia de
autocorrelación y heterocedasticidad es esperable, lo que invalida
los errores estándar OLS sin afectar la consistencia del estimador
puntual. Por eso la inferencia se hace con HAC.

### 5.2.2 Errores estándar HAC de Newey-West (1987) [FF-008]

Los errores estándar HAC corrigen la presencia de
autocorrelación y heterocedasticidad de forma consistente bajo
hipótesis generales sobre la dependencia temporal de los residuos.
El truncamiento de banda se elige automáticamente con la regla
de Newey-West (1994): $m = \lfloor 4 \cdot (T/100)^{2/9} \rfloor$,
donde $T$ es el número de observaciones mensuales. Para
$T \approx 180$ (15 años de datos mensuales), $m \approx 5$, lo que
es suficiente para capturar la dependencia de corto plazo en
retornos mensuales sin perder potencia estadística.

Los $p$-valores asociados a cada $\hat\beta_{i,k}$ y a $\hat\alpha_i$
se reportan con la distribución $t$ de Student. La significancia
estadística se evalúa al 1%, 5% y 10%, con asteriscos
correspondientes.

### 5.2.3 Estimación GMM de Hansen (1982) [FF-018]

GMM ofrece tres ventajas operativas para esta tesis. Primero, los
errores estándar son robustos bajo condiciones más generales que
HAC. Segundo, GMM permite estimar sistemas de ecuaciones
simultáneamente, lo que es útil para estimar conjuntamente los
alfas de los 19 ETF efectivamente analizados en un solo paso.
Tercero, GMM produce naturalmente el **test de sobre-identificación
de Hansen**, que evalúa si el modelo factorial es consistente con
los datos conjuntos.

En esta tesis, GMM se aplica como validación cruzada de los
resultados OLS/HAC en los 19 ETF analizados simultáneamente. La
especificación sigue a Cochrane (2005) *Asset Pricing* (citado en
cap. 4): el vector de momentos incluye los residuos ortogonales a
los factores, y la matriz de pesos inicial es la identidad,
iterada una vez con la matriz de HAC de los residuos.

El **test J de Hansen** evalúa la hipótesis nula de que el
modelo factorial es correcto. Un $p$-valor bajo (<0,05) indica
que el modelo no explica adecuadamente la estructura de retornos
del ETF y motiva el paso a modelos más ricos (FF3F → FF5F, o
q-factor de Hou-Xue-Zhang [FF-014]).

## 5.3 Comparación entre modelos: el test GRS

La pregunta ¿qué modelo factorial explica mejor la cross-section de
retornos de los ETF con foco Chile? se aborda con el **test F de
Gibbons, Ross y Shanken (1989)** [FF-009]. El test evalúa la
hipótesis nula conjunta:

$$
H_0: \alpha_1 = \alpha_2 = \dots = \alpha_N = 0.
$$

Bajo $H_0$ y bajo el supuesto de normalidad, el estadístico
$F_{GRS}$ sigue una distribución $F(N, T-N-K)$ con $N$ grados de
libertad en el numerador. Un $p$-valor bajo lleva al rechazo de
$H_0$ y a la conclusión de que el modelo factorial bajo
consideración no captura completamente las alphas de los ETF. En
esta tesis, el test GRS se aplica para los 19 ETF analizados
simultáneamente y para los dos sub-universos (7 BCS, 12 NYSE/LSE)
por separado, y adicionalmente para sub-universos por exposición
(Chile-pesado, smart beta, LATAM broad), reportados en
`data/processed/grs_subuniverses.csv`.

Dos detalles de implementación son críticos para la validez del
estadístico. Primero, la matriz de covarianza de los residuos
$\hat\Sigma$ se estima con divisor $T-K-1$ (grados de libertad de
las regresiones), siguiendo la convención estándar de Gibbons,
Ross y Shanken (1989) y Cochrane (2005); un divisor distinto
(e.g., $T-1$) infla artificialmente el estadístico $F$. Segundo,
la matriz de momentos $\Omega$ de los factores se calcula sin
incluir la constante, de modo que el estadístico resultante es
exactamente el $F_{GRS}$ clásico. Ambas convenciones se validaron
en el cycle 7 con datos sintéticos contra implementaciones de
referencia (ver `reviews/cycle_7_corrections.md`).

La expectativa a priori era que el $p$-valor del GRS fuera menor
para los ETF BCS por su mayor tracking error residual. Esta
expectativa **no se confirmó**: como se reporta en el capítulo 6,
ninguna especificación rechaza la nula conjunta una vez corregida
la tasa libre de riesgo y la convención del estadístico.

## 5.4 Tests específicos para las hipótesis

### 5.4.1 H1 — Exposición factorial jurisdiccional (BCS vs NYSE/LSE)

Para contrastar la H1, se estiman las regresiones factoriales
para los 19 ETF analizados y se compara la magnitud y la significancia de las
betas factoriales entre los dos sub-universos. La hipótesis
operativa es:

$$
H_{1,0}: \bar\beta_{BCS,k} = \bar\beta_{NYSE/LSE,k}, \quad
\text{para cada factor } k,
$$

donde $\bar\beta_{BCS,k}$ es la media muestral (a través de los 7
ETF BCS) de la beta estimada respecto del factor $k$, y similarmente
para NYSE/LSE. El contraste principal es un **test $t$ de Welch**
(dos muestras independientes sin suponer varianzas iguales),
complementado con el test no paramétrico de **Mann-Whitney U** y un
**bootstrap de bloques** sobre la diferencia de medias para obtener
intervalos de confianza robustos a la dependencia temporal. La
significancia se evalúa además con la **corrección de Holm** por
testeo múltiple sobre la familia de contrastes de la hipótesis.

Si la H1 se confirma, los ETF NYSE/LSE muestran betas
significativamente mayores en valor absoluto que los ETF BCS, y la
diferencia es estadísticamente significativa al 5%. La magnitud
de la diferencia se reporta como porcentaje del promedio NYSE/LSE
para facilitar la interpretación económica.

### 5.4.2 H2 — Smart beta mirage en BCS

El test del "smart beta mirage" sigue conceptualmente a Huang, Song y
Xiang (2024) [FF-010]. Dado que los ETF BCS tienen series cortas y no
existen datos públicos de los subyacentes pre-listing, la tesis
implementa una **versión transversal operativa**: se estima el alfa de
Jensen del modelo FF5F para cada ETF y se contrasta la hipótesis

$$
H_{2,0}: \bar\alpha^{FF5F}_{BCS} = \bar\alpha^{FF5F}_{NYSE/LSE},
$$

con un test $t$ de Welch, complementado con bootstrap de bloques sobre
la diferencia de medias. La lógica es que un mirage más intenso en BCS
implicaría alphas post-listing más erosionados (más bajos) que en
NYSE/LSE. Crucialmente, la comparación exige **homogeneizar la tasa
libre de riesgo por jurisdicción monetaria** (§5.1): de lo contrario,
el diferencial de tasas CLP-USD contamina la diferencia de alphas.
Como se reporta en el capítulo 6, el contraste corregido resulta no
concluyente (p=0,226).

La metodología original pre/post-listing ($\Delta\alpha_i =
\hat\alpha_{i,\text{post}} - \hat\alpha_{i,\text{early}}$ sobre ventanas
de 24 meses, con contraste Mann-Whitney entre jurisdicciones) queda
especificada como **extensión futura** (cap. 8), pendiente de datos de
subyacentes pre-listing.

### 5.4.3 H3 — Momentum en ETF LATAM

La H3 se contrasta incluyendo UMD/WML como factor adicional en
la regresión de Carhart (4F). La significancia del coeficiente
$\hat\beta_{i,UMD}$ en la media de los 19 ETF analizados, y específicamente
en los ETF Chile-pesado (IT NOW IPSA, ECH-CLP, ECH-USD), es el
test directo. Se espera que $\hat\beta_{i,UMD}$ sea pequeño y no
significativo, replicando el hallazgo de French para los
Emerging 5F y los resultados de Cakici, Tang y Yan (2016) [FF-033]
que muestran momentum débil en EM.

Adicionalmente, se especifica como **extensión futura** (no implementada
en esta versión) un **test de cartera mimic UMD**: portafolios ordenados
por tercil de retorno pasado (12-2 meses) para evaluar si la diferencia
de retorno entre el tercil superior e inferior es significativa. En la
versión corregida (cycle 7), el contraste de la media de t-stats se
complementa con un test binomial de signos, corrección de Holm sobre la
familia de hipótesis, y bootstrap de bloques con IC 95%.

## 5.5 Métricas de performance (12 métricas)

Para cada ETF y para cada jurisdicción (BCS, NYSE/LSE, global),
se calculan las siguientes 12 métricas sobre la serie mensual
de retornos en exceso:

1. **Sharpe ratio anualizado:** $\text{SR} = \sqrt{12} \cdot
   \bar{r}/\sigma_r$.
2. **Sortino ratio anualizado:** análogo al SR, usando la
   desviación estándar de los retornos negativos.
3. **Treynor ratio:** $\text{TR} = \bar{r}/\hat\beta_M$.
4. **Information ratio (IR):** $\text{IR} = \bar\alpha / \sigma(\alpha)$,
   donde $\alpha$ es el alfa de series temporales de la
   regresión.
5. **Jensen's α** (anualizado): coeficiente de la regresión
   factorial, multiplicado por 12.
6. **Maximum drawdown:** la mayor pérdida peak-to-trough sobre
   la serie de retornos acumulados.
7. **Tracking error:** desviación estándar de la diferencia
   entre el retorno del ETF y el retorno del factor Mkt-RF de
   emergentes (benchmark común a todo el universo), anualizada.
   No se usa el benchmark declarado de cada ETF porque no hay
   series públicas completas para todos ellos.
8. **Calmar ratio:** retorno anualizado dividido por maximum
   drawdown absoluto.
9. **Omega ratio:** probabilidad de retornos positivos
   dividida por probabilidad de retornos negativos, sobre un
   umbral dado.
10. **Upside capture ratio:** retorno promedio en meses de
    mercado al alza dividido por el retorno del benchmark en
    esos mismos meses.
11. **Downside capture ratio:** análogo al upside, para meses
    de mercado a la baja.
12. **M² (Modigliani-Modigliani):** retorno del ETF
    apalancado/desapalancado para tener la misma volatilidad que
    el benchmark, menos el retorno del benchmark.

Las métricas se calculan mensualmente sobre la ventana de
estimación y se resumen por ETF y por jurisdicción. La
descomposición por métrica es el insumo principal para la
discusión del capítulo 7.

La interpretación económica de cada métrica es estándar. El
Sharpe ratio penaliza tanto la varianza al alza como a la
baja, lo que en presencia de distribuciones asimétricas (como las
de los retornos de ETF con subyacente emergente) puede sub-estimar
la performance real. El Sortino ratio corrige esto usando sólo
la varianza negativa. El Treynor ratio requiere una estimación
previa de la beta Mkt-RF y, por tanto, está sujeto a la elección
del portafolio de mercado. El IR es la métrica preferida para
evaluar gestores activos porque mide explícitamente el alfa
generado por unidad de riesgo activo. La Maximum Drawdown es la
métrica que mejor captura la *experiencia* del inversionista, en
particular su capacidad de aguantar psicológicamente las
pérdidas. El Calmar ratio y el M² son métricas de
*risk-adjusted return* complementarias al Sharpe.

Para los ETF con foco Chile, las métricas 9 a 12 (Omega, upside
capture, downside capture, M²) son especialmente relevantes para
discriminar entre las tesis *value* / *quality* / *momentum* /
*low-vol* que ofrecen los distintos ETF del universo. La
comparación de upside/downside capture entre un ETF BCS IT NOW
IPSA y el ECH-CLP, por ejemplo, entrega información sobre si la
replicación in-kind en la BCS produce efectivamente un
comportamiento más estable en mercados a la baja.

## 5.6 Análisis del diferencial jurisdiccional

La pregunta central de la tesis —¿existe un diferencial
jurisdiccional entre BCS y NYSE/LSE?— se aborda con tres
análisis complementarios:

**(i) Comparación de medias por factor.** Se testean
$H_{1,0}$ definida en §5.4.1 con un test $t$ para cada beta
factorial.

**(ii) Comparación de alphas por modelo.** Se contrastan las
distribuciones de Jensen's α entre BCS y NYSE/LSE para cada
uno de los 4 modelos (CAPM, FF3F, Carhart, FF5F). Se espera
que la diferencia sea más marcada para los modelos más
restringidos (CAPM) y menos marcada para los modelos más
flexibles (FF5F).

**(iii) Comparación de las 12 métricas de performance.** Se
contrastan las distribuciones de cada métrica entre BCS y
NYSE/LSE con tests no paramétricos (Mann-Whitney U) y
paramétricos (t de Student para muestras independientes,
cuando la distribución lo justifique).

Los tres análisis se reportan en el capítulo 6 con sus
respectivos $p$-valores y magnitudes de efecto (diferencia
de medias estandarizada, o *Cohen's d*).

## 5.7 Robustez y análisis de sensibilidad

**Implementadas en la versión corregida (cycle 7):**

- **Homogeneización de la tasa libre de riesgo** por jurisdicción
  monetaria (TPM del BCCh para BCS, RF de Kenneth French para
  NYSE/LSE), descrita en §5.1.
- **Conversión cambiaria explícita** de los retornos BCS a USD con la
  fórmula exacta $1+r_{USD}=(1+r_{CLP})/(1+r_{USDCLP})$, que permite
  re-testear la H1 en moneda común y descomponer el diferencial de
  betas (cap. 6 §6.3.1, cap. 8 §8.4).
- **Corrección de Dimson** por thin trading (regresión con un rezago y
  un adelanto del factor Mkt-RF) para los ETF BCS con retornos cero
  frecuentes.
- **Corrección de Holm** por testeo múltiple sobre la familia de
  contrastes de las tres hipótesis, y **bootstrap de bloques** para
  intervalos de confianza de las diferencias de medias.
- **Validación del estadístico GRS** contra datos sintéticos con
  resultado conocido, fijando la convención estándar (divisor $T-K-1$,
  $\Omega$ sin constante).

**Extensiones pendientes (a desarrollar en trabajo futuro):**

**(i) Fecha de inicio común.** Repetir el análisis sobre la ventana
común 2017-2026 para igualar los períodos muestrales de BCS y NYSE/LSE.
Esto reduce la potencia para los ETF NYSE/LSE pero asegura que las
diferencias no se deban a un período muestral desigual.

**(ii) Regresiones con constante trimestral.** Añadir una constante
específica por trimestre calendario para controlar estacionalidad
(turn-of-the-year, turn-of-the-month effects).

**(iii) Regresiones por tercil de AUM.** Estimar el modelo FF3F por
tercil de AUM para testear si el tamaño relativo del ETF (proxy de
liquidez) modera el ajuste factorial. La predicción basada en Ben-David
et al. (2018) [FF-019] es que los ETF con mayor AUM muestran mayor
contaminación por arbitraje y alphas más pequeñas en valor absoluto.

**(iv) Exclusión de la crisis COVID (2020-2021).** Repetir el análisis
excluyendo 2020-2021 para verificar que los resultados no se deban a un
shock extremo.

Adicionalmente, se especifica un análisis de **subsample estabilidad**
(rolling-window) con ventanas de 36, 48 y 60 meses para verificar que
los coeficientes factoriales son estables a lo largo del tiempo, con la
predicción de la literatura de smart beta de que los coeficientes
cambian sistemáticamente después del lanzamiento de los smart beta ETFs
(Huang, Song y Xiang 2024 [FF-010]).

## 5.8 Especificación técnica del software

Todos los cálculos se implementan en Python 3.11+ con las
siguientes bibliotecas:

- `pandas` y `numpy` para manipulación de datos.
- `statsmodels` para OLS, WLS, GMM, y errores estándar HAC.
- `linearmodels` para paneles y GMM robusto.
- `scipy.stats` para tests de Mann-Whitney, Jarque-Bera, ADF.
- `matplotlib` y `seaborn` para gráficos.
- `yfinance` para descarga de precios NYSE/LSE.
- `Kenneth R. French Data Library` (paquete Python
  `getFamaFrenchFactors` o descarga manual) para factores.

El notebook reproducible (`notebook_reproducible.ipynb`)
contiene el pipeline de extremo a extremo. La sección "setup" del
notebook fija las versiones de las bibliotecas; la sección
"descarga" automatiza la obtención de precios; la sección
"limpieza" documenta el tratamiento de outliers y dividendos;
las secciones "modelos", "métricas" y "diferencial
jurisdiccional" ejecutan las regresiones y los tests; y la
sección "export" guarda los resultados en CSV/PNG.

---

## Notas de capítulo 5 (no entran en el conteo de 2.500 palabras)

- Citas en el cuerpo: FF-001, FF-005, FF-006, FF-007, FF-008,
  FF-009, FF-010, FF-011, FF-014, FF-018, FF-033.
- La especificación se inspira en Cochrane (2005) *Asset Pricing*,
  que se agregará a la bibliografía en ciclo 3 con verificación
  completa.
- La regla de truncamiento Newey-West (1994) [FF-008 actualizado] se
  documenta en el cuerpo; el paper original de Newey-West es de
  1987.
- El número exacto de lags de truncamiento se calibra en la
  implementación con tests de significancia sobre los
  residuos.
- En el capítulo 6 (resultados) se reportan las tablas con los
  coeficientes estimados, sus errores estándar HAC, los $p$-valores
  y los $R^2$ ajustados, junto con los estadísticos GRS.
- Los tamaños muestrales son heterogéneos: ETF BCS tienen
  series más cortas (algunos desde 2017, otros desde 2020); ETF
  NYSE/LSE tienen series más largas (ECH desde 2007, otros
  desde 2010). El análisis de sensibilidad a la fecha de inicio
  común (e.g., 2017) se reporta en el capítulo 7.
