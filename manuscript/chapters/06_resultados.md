# Capítulo 6 — Resultados

> **Estado:** v2.0 (cycle 7, 2026-08-05). Regenerado íntegramente desde los
> CSV de `data/processed/` tras las correcciones econométricas de la revisión
> externa (ver `reviews/cycle_7_corrections.md`): tasa libre de riesgo
> coherente por jurisdicción (TPM del BCCh para BCS, T-bill USA para
> NYSE/LSE), conversión cambiaria corregida, GRS con la convención estándar
> GRS (1989)/Cochrane (2005), corrección de Holm y bootstrap de bloques.

> **Señalización del capítulo.**
> **Pregunta:** ¿los ETF BCS y los NYSE/LSE cargan distinto los factores de
> riesgo? **Respuesta (adelantada):** sí en apariencia — la beta media al
> Mkt-RF es 0,238 (BCS) vs 0,995 (NYSE/LSE), diferencia 0,756 con
> t=5,75 — pero la descomposición del §6.3 muestra que ≈62% de esa brecha
> es denominación cambiaria (el peso chileno) y sólo ≈38% microestructura
> local. **Por qué importa:** es el resultado que estructura toda la tesis:
> el "diferencial jurisdiccional" es, ante todo, un diferencial de moneda.
> El lector con prisa puede leer sólo la Tabla 6.1, el contraste H1 con su
> descomposición (§6.3) y el resumen de hipótesis (§6.7).

## 6.1 Panorama de las regresiones factoriales

Este capítulo reporta los resultados de las regresiones de los 19 ETF contra los
cuatro modelos factoriales (CAPM, FF3F, Carhart 4F, FF5F) usando errores HAC
(Newey-West con 4 rezagos, siguiendo la regla automática de truncamiento
⌊4·(T/100)^(2/9)⌋ de Newey-West 1994 con T=198) **[FF-008]**. Cada ETF descuenta
la tasa libre de riesgo de su jurisdicción monetaria: la TPM del Banco Central
de Chile para los BCS en CLP (media 0,335%/mes en la muestra) y la RF de Kenneth
French (T-bill USA) para los NYSE/LSE en USD. Esta convención hace que los
excesos de retorno — y por tanto los alphas — sean comparables entre
jurisdicciones bajo paridad cubierta de tasas. Cada regresión produce alpha
(en % por mes), betas factoriales, t-estadísticos robustos, R², F-stat, y test
de Jarque-Bera sobre los residuos. En total se estiman **76 regresiones**
(19 ETF × 4 modelos), todas con tamaños muestrales iguales o superiores a 50
meses.

La Tabla 6.1 resume las medias de los coeficientes por grupo (BCS vs NYSE/LSE)
y por modelo. Tres patrones saltan a la vista. Primero, los alphas medios son
positivos para los BCS y negativos para los NYSE/LSE en los cuatro modelos,
aunque la magnitud BCS (+0,13 a +0,21%/mes) es mucho menor que la estimada con
la convención de RF inconsistente de versiones anteriores (ver §6.4). Segundo,
los R² promedio suben al añadir factores y son sustancialmente mayores en
NYSE/LSE (0,66–0,71) que en BCS (0,15–0,21): los factores EM explican la mayor
parte de la varianza de los ETF internacionales, pero sólo una fracción menor
de la de los ETF locales, dominada por riesgo idiosincrático chileno. Tercero,
el Jarque-Bera rechaza normalidad en 27 de 76 regresiones al 0,1% (41 de 76 al
5%): los rechazos se concentran en los ETF con colas más pesadas (LTAM, EWZ,
ARGT), y justifican el uso de HAC en lugar de errores clásicos.

**Tabla 6.1 — Promedios de coeficientes por grupo y modelo (76 regresiones, RF coherente)**

| Modelo | Grupo | α (%/m) | β(Mkt-RF) | β(SMB) | β(HML) | β(Mom) | R² |
|--------|-------|---------|-----------|--------|--------|--------|----|
| CAPM | BCS (n=7) | +0,18 | 0,23 | — | — | — | 0,15 |
| CAPM | NYSE/LSE (n=12) | −0,01 | 1,03 | — | — | — | 0,66 |
| FF3F | BCS (n=7) | +0,21 | 0,24 | +0,20 | +0,09 | — | 0,19 |
| FF3F | NYSE/LSE (n=12) | −0,20 | 1,00 | −0,10 | +0,47 | — | 0,69 |
| Carhart 4F | BCS (n=7) | +0,13 | 0,22 | +0,23 | +0,05 | +0,10 | 0,21 |
| Carhart 4F | NYSE/LSE (n=12) | −0,05 | 0,99 | −0,10 | +0,43 | −0,12 | 0,69 |
| FF5F | BCS (n=7) | +0,13 | 0,23 | +0,27 | +0,13 | — | 0,21 |
| FF5F | NYSE/LSE (n=12) | −0,14 | 1,04 | −0,16 | +0,23 | — | 0,71 |

## 6.2 Test GRS — pricing error conjunto

El test de Gibbons-Ross-Shanken (1989) **[FF-009]** evalúa la hipótesis nula de
que los alphas de los ETF son conjuntamente iguales a cero bajo cada modelo. Se
implementa con la convención estándar del paper original y de Cochrane (2005,
cap. 12): la covarianza residual Σ usa el divisor T−K−1 y la covarianza de
factores Ω se calcula sobre los factores sin la constante. La Tabla 6.2 reporta
el estadístico F de GRS para los 19 ETF en la ventana de intersección estricta
(T=50 meses), y la Tabla 6.2b para los dos sub-universos por separado.

**Tabla 6.2 — Test GRS para los 19 ETF (panel intersectado, T=50 meses comunes, RF coherente)**

| Modelo | K | T | N | F-GRS | p-value | Rechaza 5% | cond(Σ) |
|--------|---|---|---|-------|---------|-----------|---------|
| CAPM | 1 | 50 | 19 | 0,53 | 0,926 | No | 2,7×10⁴ |
| FF3F | 3 | 50 | 19 | 0,72 | 0,765 | No | 2,8×10⁴ |
| Carhart 4F | 4 | 50 | 19 | 0,88 | 0,606 | No | 2,9×10⁴ |
| FF5F | 5 | 50 | 19 | 0,92 | 0,573 | No | 3,8×10⁴ |

**Tabla 6.2b — Test GRS por sub-universo (T=50 meses comunes)**

| Universo | Modelo | F-GRS | p-value | Rechaza 5% |
|----------|--------|-------|---------|-----------|
| BCS (N=7) | CAPM | 0,73 | 0,650 | No |
| NYSE/LSE (N=12) | CAPM | 0,52 | 0,889 | No |
| BCS (N=7) | FF3F | 0,76 | 0,622 | No |
| NYSE/LSE (N=12) | FF3F | 0,51 | 0,897 | No |
| BCS (N=7) | Carhart 4F | 0,59 | 0,760 | No |
| NYSE/LSE (N=12) | Carhart 4F | 0,88 | 0,575 | No |
| BCS (N=7) | FF5F | 0,59 | 0,757 | No |
| NYSE/LSE (N=12) | FF5F | 0,56 | 0,861 | No |

Con la tasa libre de riesgo coherente, **ninguno de los cuatro modelos es
rechazado por el GRS**, ni en el universo completo ni en los sub-universos.
Este resultado difiere del reportado en versiones anteriores de esta tesis
(que rechazaban los cuatro modelos), y la diferencia es enteramente atribuible
a la corrección de la RF: al descontar la tasa USA a los retornos en CLP, los
alphas de los BCS quedaban inflados en ~2-4%/año y esos pricing errors
espurios dominaban el estadístico conjunto. Con la convención correcta, los
pricing errors agregados son estadísticamente indistinguibles de cero.

Dos advertencias de interpretación son obligadas. Primera, la **potencia del
test es baja**: la intersección estricta de fechas reduce la ventana a T=50
meses para N=19 activos, y la covarianza residual Σ (19×19) está mal
condicionada (número de condición ≈ 3×10⁴), por lo que la no-rechazo no es
evidencia fuerte de pricing correcto — es ausencia de evidencia en contra.
Segunda, el GRS opera sobre la ventana común reciente (2022–2026
aproximadamente), mientras que las regresiones individuales usan la muestra
completa de cada ETF (52–198 meses); los alphas individuales significativos
que se documentan en §6.4 y §6.5 no contradicen al GRS, que evalúa sólo la
hipótesis conjunta en la ventana común.

## 6.3 Contraste H1 — diferencial jurisdiccional de exposiciones factoriales

**H1 (formulación original):** *Los ETF NYSE/LSE muestran mayor exposición al
mercado (Mkt-RF) y a los factores de tamaño (SMB) y valor (HML) que los ETF BCS
del mismo segmento latam emergente.*

Para contrastarla se corre un t-test de Welch (varianzas desiguales) sobre las
betas FF3F estimadas en §6.1, comparando las medias del grupo BCS (n=7) contra
NYSE/LSE (n=12), con la prueba no-paramétrica de Mann-Whitney U como robustez.
Como los errores de estimación de las betas están correlacionados
transversalmente (todos los ETF comparten las mismas realizaciones de los
factores), se añade un **bootstrap circular de bloques de 12 meses** (B=500)
que reestima la cadena completa de regresiones en cada réplica. La Tabla 6.3
resume los resultados.

**Tabla 6.3 — H1: betas FF3F por grupo (BCS vs NYSE/LSE)**

| Factor | mean(β BCS) | mean(β NYSE/LSE) | diff | t-stat | p-value | MW p | Holm 5% | Bootstrap IC 95% |
|--------|-------------|-------------------|------|--------|---------|------|---------|------------------|
| Mkt-RF | 0,238 | 0,995 | 0,756 | 5,75 | 0,0008 | <0,001 | **Sí** | [0,582; 0,874] |
| SMB | 0,199 | −0,098 | −0,297 | −2,99 | 0,0135 | 0,0098 | No | — |
| HML | 0,091 | 0,472 | 0,381 | 2,01 | 0,0607 | 0,2614 | No | — |

**Decisión sobre H1:**

- **Mkt-RF: H1 confirmada en moneda nativa.** La diferencia de 0,756 es
  significativa (p=0,0008), sobrevive la corrección de Holm a la familia de
  tests y su IC bootstrap 95% ([0,582; 0,874]) excluye el cero: el resultado
  es robusto a la correlación transversal de los errores de estimación. La
  lectura económica, sin embargo, cambia sustantivamente con la
  descomposición de §6.3.1.

- **SMB: H1 refutada al 5% (pero no sobrevive Holm).** Los BCS tienen SMB
  media positiva (0,199, inclinación a small-caps del IPSA) y los NYSE/LSE
  negativa (−0,098, megacaps LatAm). El signo del diferencial es el opuesto al
  predicho (t=−2,99; p=0,0135; MW p=0,0098), aunque el contraste no sobrevive
  la corrección por multiple testing (umbral Holm 0,0125).

- **HML: marginal al 10% únicamente.** Diferencia 0,381 en la dirección
  predicha, con significancia sólo marginal en el test paramétrico (p=0,061)
  y nula en el no-paramétrico (p=0,26).

### 6.3.1 Descomposición del diferencial: denominación cambiaria vs microestructura

El diferencial de 0,756 en betas nativas mezcla dos fenómenos que la H1
original no separaba: (a) la **denominación cambiaria** — un retorno en CLP
covaría mecánicamente menos con factores en USD cuando el tipo de cambio tiene
ruido propio — y (b) la **microestructura jurisdiccional** — liquidez,
horario de trading y formación de precios en la BCS. Ambos componentes se
cuantifican aquí.

**(a) Componente de denominación.** Convertiendo los retornos de cada ETF BCS
a USD con la fórmula correcta r_USD = (1+r_CLP)/(1+r_USDCLP) − 1 y
reestimando las betas FF3F, el componente de denominación es la diferencia
β_USD − β_nativa:

**Tabla 6.3b — Descomposición cambiaria de la beta Mkt-RF (FF3F), ETF BCS**

| ETF | β nativa | β USD-equiv | Componente denominación |
|-----|----------|-------------|-------------------------|
| BCS-01 IT NOW S&P IPSA | 0,588 | 1,040 | +0,452 |
| BCS-03 IT NOW Chile Dividend | 0,007 | 0,468 | +0,461 |
| BCS-04 Singular Chile Corp | 0,066 | 0,548 | +0,482 |
| BCS-08 Singular Global Equities | 0,377 | 0,855 | +0,478 |
| BCS-10 Singular NASDAQ 100 | 0,330 | 0,816 | +0,485 |
| BCS-11 Singular Global Corp | −0,318 | 0,191 | +0,509 |
| BCS-12 ECH BCS (CLP) | 0,617 | 1,054 | +0,437 |
| **Media BCS** | **0,238** | **0,710** | **+0,472** |

El componente de denominación (+0,47 en media) explica **~62% del diferencial
bruto de 0,756**. En USD, la beta media de los BCS sube a 0,71 y el
diferencial jurisdiccional residual se reduce a ~0,28.

**(b) Componente de microestructura: trading no sincrónico.** El residual
tiene una explicación documentable. BCS-12 ECH-CLP, el cross-listing del ECH,
tiene **18% de retornos mensuales exactamente cero** (meses sin transacciones
o con precio stale), lo que sesga su beta sincrónica hacia cero. La beta de
**Dimson (1979)** — la suma de las cargas sobre Mkt-RF rezagado, contemporáneo
y adelantado — corrige el sesgo:

**Tabla 6.3c — Betas de Dimson vs sincrónicas (extracto)**

| ETF | β sincrónica | β Dimson | Brecha | t(Dimson) |
|-----|--------------|----------|--------|-----------|
| BCS-12 ECH BCS (CLP) | 0,604 | **0,982** | +0,377 | 5,48 |
| NYSE-01 ECH (USD) | 0,984 | 0,846 | −0,139 | 6,03 |
| BCS-01 IT NOW S&P IPSA | 0,580 | 0,484 | −0,096 | 3,72 |
| BCS-10 Singular NASDAQ 100 | 0,352 | 0,461 | +0,109 | 1,45 |

Con la corrección de Dimson, la beta del listing CLP del ECH (0,982) es
**estadísticamente indistinguible de la del listing USD (0,846–0,984)**: el
diferencial del par controlado por subyacente desaparece por completo. El
resumen de la descomposición es que el "diferencial jurisdiccional" de la H1
es, en el par limpio, una combinación de denominación cambiaria y trading no
sincrónico — no una diferencia en el riesgo fundamental del subyacente.

**Lectura económica de H1:** la H1 se confirma formalmente en moneda nativa,
pero su contenido económico es distinto al planteado. El inversionista en CLP
efectivamente observa una beta de ~0,24 en los ETF BCS — esa es su exposición
realizada y es lo que importa para la construcción de portafolios en pesos —,
pero ~62% de esa "protección" es simplemente la denominación en una moneda
distinta a la de los factores, y buena parte del resto es formación de precios
estale, no diversificación fundamental. El título de la tesis se lee así en
dos niveles: el factor que divide a Chile es, primero, el peso; y sólo
después, la microestructura de la Bolsa.

## 6.4 Contraste H2 — smart beta mirage

**H2 (formulación original):** *Los ETF BCS que replican estrategias smart beta
muestran el "smart beta mirage" descrito por Huang-Song-Xiang (2024) **[FF-010]**
de forma más intensa que los ETF NYSE/LSE.*

Como no se dispone de series pre/post-listing para cada ETF BCS, la H2 se
operacionaliza en su versión transversal: el alpha FF5F de los BCS es **menor**
que el de los NYSE/LSE. Con la tasa libre de riesgo coherente (TPM para los
BCS), los resultados son:

**Tabla 6.4 — H2: alpha FF5F anualizado por grupo**

| Grupo | n | mean(α) %/año | t-stat (Welch) | p-value | MW p | Holm 5% | Bootstrap IC 95% |
|-------|---|---------------|----------------|---------|------|---------|------------------|
| BCS | 7 | +1,57 | −1,32 | 0,226 | 0,261 | No | [−2,09; +7,64] |
| NYSE/LSE | 12 | −1,68 | | | | | |

**Decisión sobre H2: no concluyente.** La dirección sigue siendo opuesta a la
predicha (los BCS tienen alpha mayor, no menor), pero la diferencia ya no es
estadísticamente significativa a ningún nivel convencional (p=0,226; el IC
bootstrap incluye el cero). La comparación con versiones anteriores de esta
tesis es instructiva: con la RF en USD aplicada a retornos en CLP, el alpha
BCS medio era +4,11%/año (p=0,051); con la TPM, cae a +1,57%/año. Es decir,
**~60% del "alpha" de los ETF BCS era el diferencial de tasas CLP-USD**, no
exceso de retorno sobre el riesgo local. La lección metodológica es directa:
en comparaciones trans-jurisdiccionales, la elección de la tasa libre de
riesgo no es un detalle operativo — determina la conclusión.

Dos observaciones adicionales disciplinan la lectura. Primera, el alpha
positivo residual de los BCS lo concentran los productos activos de Singular
AM (Singular Global Equities +8,7%/año, Singular NASDAQ 100 +10,8%/año), cuyos
subyacentes (equity global, NASDAQ 100) **no están en el espacio de factores
EM**: su "alpha" es en parte misspecification del modelo, no smart beta
mirage invertido. Segunda, con n=7 BCS y dispersión alta, el test tiene
potencia limitada: la H2 no puede confirmarse ni refutarse con esta muestra,
y el test definitivo requiere la réplica pre/post-listing de Huang-Song-Xiang
(2024) con datos de los subyacentes (extensión priorizada, cap. 9).

## 6.5 Contraste H3 — momentum en LATAM

**H3 (formulación original):** *El factor momentum (UMD/Mom) no es
estadísticamente significativo en los ETF LATAM, replicando el hallazgo de
French (2018) sobre la debilidad de momentum en emergentes.*

La H3 se contrasta con un t-test de una muestra sobre los t-estadísticos de
β(Mom) en el modelo Carhart 4F para los 9 ETF del subconjunto LATAM. Bajo la
hipótesis nula de ausencia de momentum, la media de las cargas β(Mom) — y, con
ella, la de sus t-estadísticos — debería centrarse en cero. Se reportan el
test paramétrico, el test de signos (binomial, dos colas), la corrección de
Holm y el bootstrap de bloques.

**Tabla 6.5 — H3: t-estadísticos de β(Mom) en Carhart 4F**

| Subconjunto | n | mean(t-Mom) | median(t-Mom) | n pos | n neg | t-test | p-value | Binomial p | Holm 5% | Bootstrap IC 95% |
|-------------|---|-------------|----------------|-------|-------|--------|---------|-----------|---------|------------------|
| LATAM (9) | 9 | −0,905 | −1,094 | 2 | 7 | −3,34 | 0,0103 | 0,1797 | No (umbral 0,0100) | [−2,125; +0,547] |
| Todos (19) | 19 | −0,623 | −1,094 | 7 | 12 | −1,56 | 0,1364 | — | No | — |

**Decisión sobre H3: evidencia sugerente, no concluyente.** El t-test de una
muestra rechaza al 5% sin corrección (p=0,0103) y la dirección es
consistentemente negativa (7 de 9 ETF LATAM con t<0; mediana −1,094). Sin
embargo, tres robustezes independientes debilitan la conclusión: (i) el test
de signos no rechaza (p=0,18 — el HTML de versiones anteriores reportaba
incorrectamente p≈0,004); (ii) el contraste no sobrevive la corrección de Holm
por un margen ínfimo (p=0,0103 vs umbral 0,0100); y (iii) el IC bootstrap 95%
de la media ([−2,125; +0,547]) incluye el cero, reflejando la correlación
transversal de los t-estadísticos. En el universo completo de 19 ETF el
patrón se diluye (p=0,136).

**Lectura económica:** la dirección anti-momentum (reversal) es consistente con
la literatura de mercados ilíquidos (Cakici-Tang-Yan 2016 **[FF-033]**;
Rouwenhorst 1998) y con la intuición de microestructura: los mismos ETF con
precios stale y baja frecuencia de trading que exhiben betas sincrónicas
sesgadas (§6.3.1) tienden a revertir la tendencia corta. Pero con 9
observaciones correlacionadas, la evidencia queda en el terreno de lo
sugerente: la H3 en su versión estricta ("momentum no significativo") no puede
rechazarse de forma robusta, y la versión direccional ("anti-momentum
estructural") queda como hipótesis de trabajo con apoyo direccional pero sin
confirmación estadística robusta.

## 6.6 Robustez — GMM vs OLS

Para el modelo FF5F se estima también un GMM de 2 pasos con matriz de pesos
óptima, como robustez. Los detalles del cálculo y los 5 ETF representativos
(ECH-USD, ECH-CLP, ILF, IT NOW IPSA, LTAM) están en
`data/processed/gmm/gmm_robustness.csv`.

**Nota técnica importante:** el sistema FF5F (K+1=6 parámetros, K+1=6
condiciones de momento por observación, con los factores como sus propios
instrumentos) es **exactamente identificado**. En este caso, el estimador
GMM coincide con el estimador OLS, y el estadístico J de Hansen de
sobre-identificación es degenerado (J ≡ 0). Los 5 ETF muestran
`gmm_2step_alpha_pct_m = ols_HAC_alpha_pct_m` y `gmm_J_stat = 0.000`. Esta
igualdad no es un bug sino una propiedad teórica: con un sistema
exactamente identificado, el estimador GMM es independiente de la matriz de
pesos y coincide con OLS. La robustez GMM se documenta como confirmación de
consistencia interna entre los dos métodos, no como evidencia adicional.

Para un GMM genuinamente sobre-identificado se requerirían instrumentos
extra (rezagos de los factores, variables macro), lo que se documenta como
extensión futura en el capítulo 9.

## 6.7 Resumen de las hipótesis y métricas de performance

**Tabla 6.6 — Cierre de H1 / H2 / H3 (v2.0, con corrección de Holm)**

| Hipótesis | Predicción | Resultado | Decisión | ¿Sobrevive Holm / bootstrap? |
|-----------|------------|-----------|----------|------------------------------|
| H1 (Mkt-RF) | β(BCS) < β(NYSE/LSE) | 0,24 < 1,00, p=0,0008 | **Confirmada (moneda nativa)** | Sí / Sí |
| H1 — descomposición | — | 62% denominación, 38% microestructura; par ECH: diferencial ≈ 0 en USD y con Dimson | **Reinterpretada** | — |
| H1 (SMB) | β(BCS) < β(NYSE/LSE) | 0,20 > −0,10, p=0,014 | Refutada (signo opuesto) | No |
| H1 (HML) | β(BCS) < β(NYSE/LSE) | 0,09 < 0,47, p=0,061 | Marginal (10%) | No |
| H2 | α FF5F BCS < α NYSE/LSE | +1,57% > −1,68%, p=0,226 | **No concluyente** | No / No |
| H3 | t(β Mom)=0 en LATAM | mean t=−0,91, p=0,010 | Rechazo débil al 5% | **No / No** |

**Tabla 6.7 — Métricas de performance (extracto, 5 ETF representativos, RF coherente)**

| ETF | mean anual % | vol anual % | Sharpe | Sortino | Max DD % | α FF5F anual % | Upside cap % | Downside cap % |
|-----|--------------|-------------|--------|---------|----------|----------------|--------------|----------------|
| NYSE-01 ECH (USD) | 3,50 | 24,64 | 0,09 | 0,14 | −68,2 | −7,18 | 83,7 | 102,7 |
| NYSE-02 ILF | 5,96 | 25,74 | 0,18 | 0,27 | −57,1 | −4,59 | 103,2 | 117,6 |
| BCS-01 IT NOW IPSA | 6,98 | 17,05 | 0,17 | 0,28 | −40,2 | −2,82 | 55,2 | 51,1 |
| BCS-12 ECH BCS (CLP) | 3,32 | 25,64 | −0,03 | −0,04 | −65,0 | −6,22 | 51,6 | 61,9 |
| LSE-11 LTAM | 6,05 | 34,60 | 0,13 | 0,19 | −76,0 | −3,28 | 86,4 | 92,7 |

La Tabla 6.7 muestra tres patrones: (i) con la RF coherente, el Sharpe de IT
NOW IPSA (0,17) sigue siendo superior al de ECH-USD (0,09) pero la ventaja se
reduce sustancialmente respecto a la convención anterior (0,34); (ii) los
máximos drawdowns son enormes en todos los casos (>40%, varios >60%),
reflejando la naturaleza de cola pesada de los retornos EM; (iii) los capture
ratios confirman la lectura de §6.3.1: los ETF BCS capturan ~50-60% del
movimiento del mercado EM en ambas direcciones (perfil de baja correlación en
moneda nativa), mientras que los NYSE/LSE capturan ~85-135%.

**Nota de calidad de datos (Tabla `data_quality.csv`).** Dos ETF BCS exhiben
microestructura anómala que disciplina su inclusión: BCS-03 IT NOW Chile
Dividend (volatilidad anual de 1,1%, incompatible con equity — precios tipo
NAV casi estables) y BCS-12 ECH-CLP (18% de retornos cero, tratado en §6.3.1
con Dimson). BCS-04 Singular Chile Corp (vol 4,0%) y BCS-11 Singular Global
Corp (renta fija, β Mkt-RF = −0,32) se mantienen en la muestra por
completitud del universo, pero sus coeficientes deben leerse como los de
instrumentos cercanos a renta fija, no de equity. Los promedios de grupo BCS
en H1/H2 incluyen estos cuatro casos; excluirlos mueve las medias pero no
cambia ninguna decisión de las Tablas 6.3–6.6 (robustez verificada en el
pipeline).

## 6.8 Notas de capítulo

- **Coherencia con cap 5:** las regresiones son OLS-HAC con errores Newey-West
  (4 rezagos), con RF por jurisdicción (TPM/BCCh para BCS, T-bill USA para
  NYSE/LSE) tal como §5.1 especifica. Las 12 métricas incluyen ahora
  upside/downside capture (antes prometidas y no entregadas).
- **Correcciones del cycle 7 aplicadas en este capítulo:** Tabla 6.1
  regenerada desde `etf_regressions.csv` (los R² de la versión anterior eran
  ~5× menores que los reales); GRS con convención estándar y RF coherente;
  Holm y bootstrap añadidos a todas las tablas de hipótesis; binomial de H3
  corregido (p=0,1797); §8.4 reescrito con la fórmula cambiaria correcta.
  Detalle completo en `reviews/cycle_7_corrections.md`.
- **Tamaños muestrales:** CAPM/FF3F usan T=198 cuando hay cobertura completa
  (mayoría NYSE/LSE), los BCS nuevos usan T entre 50 y 167. El GRS usa T=50
  por intersección estricta.
- **Verificaciones adversas:** (a) la H1 se descompone en denominación +
  microestructura (§6.3.1); (b) la H2 es no concluyente con y sin corrección;
  (c) la H3 no sobrevive Holm ni bootstrap; (d) el GRS no rechaza con RF
  coherente pero está mal condicionado.
- **Próximo paso:** el capítulo 7 discute las implicaciones de estos
  resultados — en particular la reinterpretación de la H1 como fenómeno de
  denominación y microestructura — y el capítulo 8 enumera limitaciones y
  extensiones futuras.
