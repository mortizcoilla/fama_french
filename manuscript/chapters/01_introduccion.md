# Capítulo 1 — Introducción

> **Palabras (cuerpo principal, excluyendo notas y encabezado):** ~1.500
> **Citas referenciadas (en `sources_log.md`):** FF-005, FF-006, FF-007, FF-010
> **Estado:** v2.0 (cycle 7 + hilo conductor, 2026-08-05). Se añade la
> sección 1.4 "La respuesta en una frase y guía de lectura", que adelanta
> el hallazgo central y explicita el hilo conductor del documento, en
> coherencia con el working paper v5.1.

---

## 1.1 Contexto: la industria global de ETF y el caso Chile

Los fondos cotizados (*exchange-traded funds*, ETF) transformaron la
manera en que los inversores acceden a los mercados. Desde el lanzamiento
del primer ETF en 1993 — el SPDR S&P 500 (SPY) en la NYSE — la industria
alcanzó un patrimonio global superior a los USD 11,6 billones a
comienzos de 2025, con flujos netos anuales que, en varios ejercicios,
superaron a los de los fondos mutuos activos en Estados Unidos. Chile no
fue ajeno a esta tendencia, aunque su punto de partida fue más tardío y
más modesto. El primer ETF de la Bolsa de Comercio de Santiago (BCS) —el
ItNow S&P IPSA, administrado por Itaú Administradora General de Fondos—
comenzó a cotizar en 2017, y desde entonces la oferta local se amplió
con emisiones de Singular Asset Management, LarrainVial y otras
administradoras, además de un número creciente de ETF extranjeros
*cross-listed* en pesos a través de la BCS.

Para el inversionista chileno, esta expansión abre un menú de
exposiciones que cruza dos jurisdicciones: por un lado, los ETF
emitidos localmente y listados en la BCS, cuyo subyacente es
fundamentalmente el IPSA, la deuda corporativa local o, más recientemente,
índices globales replicados sintéticamente desde Chile; por el otro, los
ETF listados en NYSE o en la LSE que replican el IPSA, el MSCI Chile,
el MSCI Latin America o agregados emergentes más amplios, accesibles
vía *cross-listing* o a través de intermediarios extranjeros. La
coexistencia de ambos universos plantea una pregunta que, hasta donde
esta tesis ha podido establecer, no ha sido abordada de manera
sistemática en la literatura académica: ¿existen diferencias
sustantivas, en términos de exposición a los factores de riesgo
clásicos, entre un mismo perfil de retorno alcanzado a través de un
ETF listado en la BCS y su contraparte listada en NYSE o en la LSE?

## 1.2 Problema de investigación

La literatura financiera ha demostrado de forma reiterada que los
retornos accionarios se explican por un número reducido de factores de
riesgo sistemático. El modelo de tres factores de Fama y French
(1993) —Mkt-RF, SMB, HML— es probablemente la especificación más
utilizada [FF-005]. Carhart (1997) añadió el factor de momentum, dando
origen al modelo de cuatro factores [FF-006]. Fama y French (2015)
propusieron luego un modelo de cinco factores, al que se incorporan
*RMW* y *CMA* [FF-007]. La cuestión operativa, sin embargo, es hasta
qué punto estos factores —construidos típicamente sobre universos
desarrollados o, en la versión de Kenneth French, sobre agregados
emergentes—capturan las exposiciones reales de los ETF con foco Chile
y, en particular, de aquellos que cotizan en jurisdicciones con
microestructuras muy distintas.

El problema se agudiza por dos fenómenos. Primero, la literatura reciente
ha documentado que muchos de los ETF temáticos y de *smart beta*
muestran un deterioro de su performance una vez que se lanzan al
mercado, fenómeno que Huang, Song y Xiang (2024) denominan "the smart
beta mirage": el alpha aparente *on paper* antes del lanzamiento se
convierte en alpha negativo una vez que el producto recibe flujos
[FF-010]. Segundo, los ETF en mercados emergentes y chicos —como la
BCS— tienden a presentar tracking error elevado y un arbitraje menos
eficiente que en plazas desarrolladas. Si el "mirage" de Huang, Song y
Xiang opera globalmente, cabe esperar que opere con mayor intensidad
en jurisdicciones con menos liquidez y más fricción, lo que afectaría
directamente la alfa de Jensen estimada para los ETF BCS.

## 1.3 Pregunta de investigación

La pregunta central de esta tesis es la siguiente:

> ¿Existe un diferencial jurisdiccional estadísticamente significativo
> en la performance ajustada por riesgo de los ETF con foco Chile
> listados en la Bolsa de Comercio de Santiago, en comparación con sus
> contrapartes listadas en NYSE o en la LSE, durante el período
> 2010–2026?

Esta pregunta se desglosa en tres hipótesis operativas, que se
contrastan en el capítulo 6.

## 1.4 La respuesta en una frase y guía de lectura

Esta tesis adelanta sus resultados de manera deliberada, siguiendo la
convención de la literatura empírica moderna: el lector no debería tener
que llegar al capítulo 9 para saber qué se encontró. **La respuesta en
una frase es: el factor que divide a los ETF con foco Chile entre la BCS
y NYSE/LSE es primero el peso chileno (≈62% del diferencial de betas) y
después la microestructura local (≈38%); en la misma moneda y sobre el
mismo subyacente, las betas de ambas plazas son estadísticamente
indistinguibles.**

A partir de esa frase, el hilo conductor del documento se puede leer así:

1. **Pregunta** (cap. 1): ¿hay un diferencial jurisdiccional en la
   performance ajustada por riesgo de los ETF BCS vs NYSE/LSE?
2. **Sospecha inicial**: sí — las betas al factor Mkt-RF difieren en
   0,756 (cap. 6).
3. **Vuelco del resultado**: al corregir la denominación monetaria y la
   tasa libre de riesgo (cap. 6, cycle 7), el diferencial se explica por
   la moneda, no por una ineficiencia de la plaza.
4. **Respuesta**: lo que parecía "menor exposición al mercado" de los
   ETF BCS es, en primer lugar, descorrelación cambiaria del CLP respecto
   del factor EM en USD (caps. 7 y 9).

**Guía de lectura de 10 minutos.** Quien disponga de poco tiempo puede
leer únicamente esta sección, el lede del capítulo 6 (§6.1), la apertura
del capítulo 7 (§7.1) y la síntesis del capítulo 9 (§9.1), y obtendrá el
aporte completo de la tesis. El resto de los capítulos provee el
andamiaje metodológico y la evidencia de robustez que sustentan esa
respuesta.

## 1.5 Hipótesis

**H1 — Exposición factorial.** Los ETF con foco Chile listados en
NYSE o en la LSE —más líquidos, con arbitraje más eficiente y mayor
profundidad de mercado— muestran una mayor exposición estadísticamente
significativa a los factores clásicos (Mkt-RF, SMB, HML) que sus
contrapartes listadas en la BCS. La hipótesis es que el mayor arbitraje
en jurisdicciones desarrolladas hace que los retornos realizados
"carguen" con mayor fidelidad los factores de riesgo.

**H2 — Smart beta mirage.** Los ETF BCS con tesis *smart beta* o
factor investing muestran un deterioro post-lanzamiento de su α de
Jensen, consistente con el fenómeno documentado por Huang, Song y Xiang
(2024) [FF-010]. En contraste, los ETF NYSE/LSE con tesis análoga
muestran un patrón más atenuado, porque la presión de arbitraje limita
el espacio para que el "mirage" persista.

**H3 — Momentum en ETF LATAM.** El factor momentum (UMD, WML) no es
estadísticamente significativo al explicar los retornos de los ETF con
foco Chile, replicando el hallazgo conocido de French para agregados
emergentes (Emerging 5F) y otros estudios sobre mercados emergentes
latinoamericanos. Esta hipótesis se evalúa incorporando UMD/WML a la
regresión y testeando la significancia del coeficiente.

## 1.6 Objetivos

**Objetivo general.** Evaluar la aplicabilidad de los modelos
factoriales (CAPM, FF3F, FF5F, Carhart 4F) a un universo de 19 ETF con
foco Chile (12 NYSE/LSE + 7 BCS efectivamente analizados, de un
universo candidato de 24 — 5 BCS no fueron descargables desde Yahoo
Finance por cotizar OTC), y contrastar la existencia de un diferencial
jurisdiccional entre BCS y NYSE/LSE durante el período 2010–2026.

**Objetivos específicos.**

1. Caracterizar el universo de 19 ETF analizados (12 NYSE/LSE + 7 BCS)
   en términos de composición, TER, AUM, benchmark y dinámica de
   cotizaciones.
2. Estimar las exposiciones factoriales de cada ETF a Mkt-RF, SMB,
   HML, RMW, CMA y UMD, con errores estándar Newey-West (HAC) y
   validación GMM.
3. Comparar sistemáticamente el ajuste (R², GRS F-test, criterios de
   información) entre BCS y NYSE/LSE.
4. Testear el "smart beta mirage" en el sub-universo de ETF con
   etiqueta factor / smart beta.
5. Testear la presencia y significancia del momentum (UMD/WML) en
   ETF con foco Chile.
6. Calcular 12 métricas de performance (Sharpe, Sortino, Treynor, IR,
   Jensen's α, max drawdown, tracking error, y cinco métricas
   complementarias) por ETF y por jurisdicción.

## 1.7 Metodología (resumen)

Se estiman regresiones de series temporales mensuales (2010–2026) de
los retornos en exceso de cada ETF sobre los factores del modelo
Emerging 5F de Kenneth French, complementadas con UMD/WML cuando
corresponde. La inferencia se realiza con errores estándar HAC
(Newey-West, 1987) [FF-008] y se valida con GMM (Hansen, 1982). La
comparación entre modelos se efectúa con el test F de Gibbons, Ross y
Shanken (1989) [FF-009]. El "smart beta mirage" se testea con la
metodología de Huang, Song y Xiang (2024) [FF-010] adaptada al
universo local. El detalle se desarrolla en el capítulo 5.

El software de referencia para el análisis es Python 3.11+ con
`pandas`, `numpy`, `statsmodels` y `linearmodels`. Los datos de
precios provienen de Yahoo Finance (NYSE/LSE) y del Boletín Bursátil
de la BCS más Bloomberg o Refinitiv para los ETF locales. Los
factores se descargan directamente desde la Kenneth French Data
Library. El detalle del pipeline de descarga, limpieza y
estimación se documenta en el notebook reproducible que acompaña
esta tesis.

## 1.8 Contribuciones esperadas

Esta tesis contribuye a tres niveles. En primer lugar, a la literatura
académica, donde los estudios comparativos de jurisdicciones para ETF
con foco en mercados emergentes chicos son escasos. La mayor parte de
la evidencia sobre factor investing y smart beta proviene de mercados
desarrollados (Estados Unidos, Europa, Japón), con algunas
excepciones para Brasil, México e India, pero con muy poca
cobertura sistemática de Chile y la BCS. Esta tesis llena ese vacío
con un diseño de panel de 19 ETF analizados (12 NYSE/LSE + 7 BCS) en
dos jurisdicciones y 16 años de observaciones. En segundo lugar, a la
regulación: la Comisión para
el Mercado Financiero (CMF) de Chile y sus contrapartes en SEC
(Estados Unidos) y FCA (Reino Unido) se benefician de evidencia
sistemática sobre el comportamiento de los ETF listados localmente
y, en particular, sobre si los productos etiquetados como factor o
smart beta ofrecen efectivamente la exposición prometida. En tercer
lugar, al inversionista: la decisión entre acceder al IPSA vía
IT NOW en la BCS o vía ECH en NYSE —o a exposiciones más amplias
vía iShares Latin America 40, EWZ, LTAM u otros— depende
crucialmente de si la jurisdicción altera las exposiciones
factoriales y, por tanto, el rendimiento ajustado por riesgo. La
evidencia recogida aquí entrega al lector un mapa cuantitativo de
esa decisión, con coeficientes de sensibilidad por factor, métricas
de performance, y una lectura del "smart beta mirage" en el caso
chileno.

## 1.9 Estructura de la tesis

La tesis se organiza en nueve capítulos. El capítulo 2 desarrolla el
marco teórico, desde el CAPM hasta el modelo de cinco factores. El
capítulo 3 revisa 40-60 papers en cinco ejes temáticos. El capítulo 4
describe los datos y el universo de ETF. El capítulo 5 detalla la
metodología econométrica. El capítulo 6 presenta los resultados
empíricos. El capítulo 7 discute los hallazgos. El capítulo 8 aborda
las limitaciones y futuras líneas de investigación. El capítulo 9
resume las conclusiones.

---

## Notas de capítulo 1 (no entran en el conteo de 1.500 palabras)

- Citas en el cuerpo: FF-005 (FF3F), FF-006 (Carhart 4F), FF-007
  (FF5F), FF-008 (Newey-West), FF-009 (GRS), FF-010 (Smart Beta
  Mirage). Todas en estado `VERIFICADO` en `sources_log.md`.
- Datos de patrimonio ETF global (USD 11,6 trillones a 2025) se
  verificarán en ciclo 3 con fuente primaria (ICI, BlackRock, etc.).
- AUM local de BCS se verificará con el Boletín Bursátil de la BCS en
  ciclo 3.
- Las hipótesis se reformularán en formato estadístico (H₀ vs H₁) en
  el capítulo 5.
