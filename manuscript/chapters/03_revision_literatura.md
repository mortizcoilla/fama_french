# Capítulo 3 — Revisión de Literatura

> **Palabras (cuerpo principal):** ~3.000
> **Citas referenciadas (en `sources_log.md`):** 32 papers
>   organizados en 5 ejes.
> **Estado:** Draft ciclo 2. Pendiente revisión de fluidez, ortotipografía
> y consistencia con capítulos 1, 2 y 6.

---

## 3.0 Introducción al capítulo

La presente revisión de literatura se organiza en cinco ejes temáticos
que recorren el problema de investigación desde el marco teórico del
*asset pricing* factorial hasta la realidad microestructural de los
mercados donde cotizan los ETF con foco Chile. El Eje A repasa las
extensiones del CAPM hacia el modelo de cinco factores y el
q-factor. El Eje B examina la evidencia sobre aplicación de estos
modelos a mercados emergentes y, específicamente, a América Latina. El
Eje C revisa la literatura sobre arbitraje de ETF, transmitividad de
shocks y eficiencia informativa. El Eje D aborda el debate crítico
sobre el *smart beta* y el *factor investing*, incluyendo el llamado
"mirage" documentado por Huang, Song y Xiang. El Eje E cierra con la
literatura sobre Chile, la BCS, los fondos de pensiones (AFPs) y la
regulación de la CMF.

## 3.1 Eje A — Modelos factoriales clásicos y extensiones

El modelo de tres factores de Fama y French (1993) [FF-005] es el
punto de partida de toda la literatura factorial posterior. La
construcción de Mkt-RF, SMB y HML sobre NYSE/Amex/Nasdaq ofrece una
referencia operativa que cualquier extensión debe tomar en cuenta.
Carhart (1997) [FF-006] añadió el factor de momentum (UMD) a la
regresión, dando lugar al modelo de cuatro factores usado masivamente
en la literatura empírica para evaluar *performance* de fondos
mutuos y, más recientemente, de ETF. Fama y French (2015) [FF-007]
incorporaron los factores de rentabilidad operativa (RMW) y de
inversión (CMA), conformando el modelo de cinco factores.

La principal línea competidora al FF5F es el *q-factor model* de Hou,
Xue y Zhang (2015) [FF-014], que reemplaza HML por una medida de
inversión y añade un factor de rentabilidad esperada sobre el equity
(ROE). Hou, Xue y Zhang argumentan que I/A y ROE absorben
conjuntamente los retornos anómalos que el FF5F no logra explicar.
La decisión entre FF5F y q-factor no es neutra para mercados
emergentes: la construcción de ROE es sensible a las normas
contables locales y a la calidad de la información financiera.

El paper fundacional del CAPM es Sharpe (1964) [FF-001], con
contribuciones paralelas de Lintner (1965) [FF-002] y Mossin (1966)
[FF-003]. Roll (1977) [FF-012] mostró la crítica más influyente: el
CAPM no es testable sin observar el verdadero portafolio de mercado.
Los tests empíricos iniciales —Black, Jensen y Scholes (1972)
[FF-016] y Fama y MacBeth (1973) [FF-017]— confirmaron parcialmente
la relación lineal entre beta y retorno, pero observaron pendientes
más planas que las predichas, anticipando las anomalías que más
tarde documentarían FF3F y FF5F.

La técnica econométrica clave para inferencia en presencia de
autocorrelación y heterocedasticidad es la matriz de covarianza
HAC de Newey y West (1987) [FF-008]. El contraste F conjunto de
Gibbons, Ross y Shanken (1989) [FF-009] permite comparar el ajuste
de varios modelos factoriales sobre un conjunto de activos. Hansen
(1982) [FF-018] estableció la base teórica de GMM, usado para
validación de sobre-identificación. Estas herramientas son las que
empleamos en el capítulo 5 de esta tesis.

## 3.2 Eje B — Asset pricing en mercados emergentes y LATAM

La aplicación de los modelos factoriales a mercados emergentes es
una agenda abierta. Bekaert y Harvey (1995) [FF-027] introdujeron un
modelo de régimen-switching para medir la integración de mercados
emergentes al mercado mundial y mostraron que la integración es
*time-varying* y no monotónica. Bekaert, Harvey y Lundblad (2007)
[FF-028] encontraron que la liquidez local, medida por la proporción
de retornos diarios cero, predice retornos accionarios en EM y que
la liberalización financiera no eliminó este efecto.

Sobre los factores clásicos en EM, Cakici, Fabozzi y Tan (2013)
[FF-030] examinaron 18 países en 3 regiones (Asia, Europa del Este,
LATAM) durante 1990-2011. Encontraron evidencia robusta del value
premium en todas las regiones, momentum robusto excepto en Europa
del Este, y superioridad de los factores locales sobre los globales
(lo que sugiere segmentación). Cakici, Tang y Yan (2016) [FF-033]
extendieron el análisis hasta 2013, con énfasis en que la value
premium persiste, la size premium sólo aparece en China, y el
momentum en Chile resulta estadísticamente significativo. Este último
hallazgo es directamente relevante para la H3 de esta tesis.

La aplicación internacional del FF5F es la de Fama y French (2017)
[FF-031], quienes testean el modelo en cuatro regiones
desarrolladas. En Japón, los coeficientes de profitability e
investment no son significativos, lo que alerta sobre la robustez
del FF5F en Asia. La literatura sobre la aplicación del FF5F a
LATAM específicamente es más escasa: la mayor parte de la evidencia
proviene de papers que incluyen Chile en un agregado EM, no
aislado.

El contexto más amplio sobre riesgo país y retornos esperados en
EM está dado por Erb, Harvey y Viskanta (1996) [FF-029], quienes
mostraron que el riesgo financiero predice retornos accionarios
futuros. De Santis e Imrohoroglu (1997) [FF-034] documentaron la
volatilidad persistentemente alta de los EM, su predecibilidad y
la ausencia de una prima por riesgo de mercado al nivel agregado.
Para Chile en particular, hay evidencia de prima de riesgo
positiva: el trabajo de *Country Risk Premium: The case of Chile*
[FF-047] estima una prima promedio de ~5,3% sobre el período
1993-2020.

## 3.3 Eje C — Estructura, arbitraje y pricing de ETF

La estructura institucional de los ETF es la fuente de su arbitraje
y de su eventual falla. Madhavan (2014) [FF-025] ofrece un survey
institucional que cubre el mecanismo de creación/redención *in-kind*,
los *Authorized Participants* (AP) y la comparación con fondos
mutuos. La pieza central del arbitraje es que un AP entrega al
emisor una canasta de activos y recibe a cambio un *creation unit*
de ETF; el proceso inverso ocurre en la redención. Cuando la
demanda por el ETF excede la oferta en el mercado secundario, el
arbitraje mantiene el precio cercano al NAV.

Sin embargo, este arbitraje no es perfecto. Petajisto (2017)
[FF-024] documenta que los precios de los ETF pueden desviarse del
NAV hasta 200 bps en promedio, con desviaciones aún mayores (100-200
bps ajustando por precios obsoletos) en ETF con subyacente
internacional o ilíquido. Las estrategias activas de arbitraje
generan retornos anormales de ~7% anual antes de costos, evidencia
de que las ineficiencias no son completamente explotadas. Engle y
Ferstenberg (2007) [FF-026] introdujeron un marco de descomposición
del retorno en NAV y error de precio que sigue siendo referencia.

Sobre los efectos en el subyacente, Ben-David, Franzoni y Moussawi
(2018) [FF-019] muestran que un aumento de una desviación estándar
en la propiedad de ETF se asocia a un aumento de ~16% de desviación
estándar en la volatilidad diaria del subyacente. El mecanismo es el
arbitraje: shocks al ETF se transmiten a los componentes vía creación
y redención. Israeli, Lee y Sridharan (2017) [FF-021] añaden un
"lado oscuro": aumento en propiedad de ETF se asocia a mayor
bid-ask spread, mayor comovement con el índice, menor earnings
response coefficient y menor cobertura de analistas. En conjunto,
estos resultados matizan la visión de los ETF como simples
"wrapper" pasivos.

La pregunta de si el arbitraje funciona en tiempo real fue atacada
por Box, Davis, Evans y Lynch (2021) [FF-023] con datos
intradía: encuentran que los retornos de los ETF no lideran los del
subyacente, contra la predicción del mecanismo de arbitraje. Las
oportunidades de arbitraje se originan en shocks al subyacente y
son corregidas por ajustes de quote, no por trading activo. Esto
implica que el tracking error no se debe a un arbitraje lento sino
a fricciones de inventario de los AP. Glosten, Nallareddy y Zou
(2021) [FF-022] complementan: la actividad de ETF mejora la
eficiencia informativa para acciones con ambiente informativo débil.
Brown, Davies y Ringgenberg (2021) [FF-020] muestran que la
actividad de arbitraje de ETF predice negativamente retornos
futuros, evidencia de demanda no fundamental.

Para la presente tesis, esta literatura tiene tres implicaciones
operativas. Primero, el tracking error de los ETF BCS debería ser
mayor que el de NYSE/LSE, porque la BCS tiene menos APs y menos
profundidad de inventario. La evidencia de Petajisto (2017)
[FF-024] sobre las ineficiencias en ETF internacionales (200 bps
de desviación promedio) proporciona una cota superior plausible
para el tracking error esperado en BCS. Segundo, el alpha
estimado de los ETF BCS debería estar más contaminado por ruido de
arbitraje, lo que introduce un sesgo de atenuación en las betas
factoriales y aumenta la varianza del alpha estimado. Tercero, la
"transmisividad" de los ETF a sus subyacentes, documentada por
Ben-David, Franzoni y Moussawi (2018) [FF-019], es una
preocupación de segundo orden, pero relevante para interpretar
correctamente los coeficientes factoriales cuando los ETF
poseídos tienen correlaciones no triviales con el subyacente.
Este último punto es particularmente importante para los ETF
BCS Chile-pesado, donde la concentración de la cartera en 30
emisiones IPSA hace que el ETF sea casi idéntico al IPSA mismo,
reduciendo la variación cross-section disponible para estimar
betas precisas.

## 3.4 Eje D — Smart beta, factor investing y momentum

La promesa del *smart beta* —que los ETF que replican carteras de
factores (value, momentum, quality, low vol) ofrecen exposición
sistemática a premios por factor—es examinada críticamente por
varios papers. Arnott, Hsu y Moore (2005) [FF-036] introdujeron
la *fundamental indexation*, mostrando que índices ponderados por
fundamentales (book value, cash flow) superaron al S&P 500
cap-weighted 1962-2004 por ~2 puntos porcentuales anuales. Este
hallazgo motivó una generación de smart beta ETFs. Cao, Hsu, Xiao
y Zhan (2017/2025) [FF-035] muestran que cuando los smart beta ETF
se negocian activamente, los flujos de fondos mutuos se vuelven
más sensibles a alphas multifactor —los inversores "aprenden" a
valorar las exposiciones factoriales a través del ETF.

La crítica más fuerte al smart beta es el "mirage" documentado por
Huang, Song y Xiang (2024) [FF-010]: el alpha de los índices smart
beta cae de aproximadamente 3% anual *on paper* (pre-listing) a
entre -0,5% y -1% anual post-listing. La explicación dominante es
*data mining* en la construcción de los índices, que infla el
backtest y atrae flujos que deprimen la performance real. Este es
un argumento central para la H2 de esta tesis: si el mirage opera
globalmente, debería operar con mayor intensidad en jurisdicciones
con menos arbitraje, como la BCS.

La crítica más amplia al campo es la de Harvey, Liu y Zhu (2016)
[FF-038], quienes censaron 316 "factors" publicados en journals
top entre 1967-2014 y concluyeron que el umbral estadístico
tradicional de t=2,0 es estadísticamente laxo dado el número de
tests realizados; recomiendan t≥3,0. La discusión del "factor zoo"
ha sido extendida por McLean y Pontiff (2016) [FF-039], quienes
muestran que el retorno de 97 predictores cae 26% out-of-sample y
58% post-publication, lo que sugiere que los inversores informados
explotan la información académica. Novy-Marx y Velikov (2016)
[FF-040] aportan una taxonomía de 23 anomalías por turnover y
costos de transacción, encontrando que la mayoría de las anomalías
con turnover inferior a 50% mensual sobreviven los costos, mientras
que las de turnover alto (short-term reversal) no sobreviven.
Frazzini, Israel y Moskowitz (2012) [FF-041] muestran con datos
reales de AQR (USD 1+ trillón) que los costos de transacción son
un orden de magnitud menores a lo estimado previamente.

Sobre el momentum específicamente, Jegadeesh y Titman (1993)
[FF-013] documentaron que estrategias que compran ganadores y
venden perdedores en horizontes 3-12 meses generan ~1% mensual en
NYSE 1965-1989. Carhart (1997) [FF-006] integró UMD/WML al FF3F.
Asness, Moskowitz y Pedersen (2013) [FF-037] documentan que
value y momentum son positivos y significativos en 8 mercados y
clases de activos, con correlación negativa entre ambos (lo que
ofrece diversificación). Sin embargo, la presencia del momentum
en EM es más débil, como documentan Cakici et al. (2013, 2016)
[FF-030, FF-033] y French para los Emerging 5F. Este es el
soporte empírico de la H3 de la tesis.

## 3.5 Eje E — Chile, BCS y mercado local

La literatura académica específica sobre Chile como mercado
accionario es menos abundante que la de Brasil o México. La
mayor parte de la investigación reciente se concentra en
publicaciones de centros locales (Universidad de Chile, PUC,
Universidad de los Andes) y en journals regionales como
*Cuadernos de Economía* o *Estudios de Economía*. Esta asimetría
geográfica en la producción académica es relevante para esta
tesis: posiciona el trabajo en un nicho poco explorado de la
literatura de asset pricing con foco Chile.

Sobre el mercado cambiario y los flujos de capital, Agosin y
Huaita (2012) [FF-045] aplican la hipótesis de *overreaction* a
los flujos de capital a mercados emergentes y encuentran que los
booms de capitales predicen contracciones futuras (sudden stops).
Agosin, Profesor Titular y Emérito de la Universidad de Chile, es
una referencia central en la literatura de economía internacional
chilena. Aldunate, Da, Larraín y Sialm (paper de trabajo, 2018)
[FF-043] estudian el impacto de los flujos de los fondos de
pensiones chilenos (AFPs) sobre el tipo de cambio peso-dólar y
sobre las desviaciones del CIP: las recomendaciones de market
timing de una advisory financiera generan flujos significativos
que inducen presión cambiaria. Este paper es clave para entender
cómo las decisiones de los AFPs (los inversionistas institucionales
más grandes de Chile) afectan el IPSA y la BCS, y para anticipar
que la presencia de AFPs en los ETF BCS locales es un canal
importante de transmisión de shocks.

Sobre la microestructura de la BCS, *Anatomy of Intraday
Volatility at the Chilean Stock Exchange* (2022) [FF-044] es el
primer estudio dedicado al patrón intradía de la volatilidad de la
BCS. Encuentra un patrón de "U" invertida con acentuación al
cierre, justifica la implementación de la subasta de cierre
(febrero 2019) y documenta la necesidad de un sistema de subasta
de apertura. Este paper es la base microestructural para discutir
la eficiencia operativa de la BCS como plaza de cotización. La
acentuación al cierre es relevante para el arbitraje de ETF, que
tiende a ser más activo en los momentos finales de la sesión
para aprovechar las diferencias entre precio y NAV.

Sobre la integración bursátil regional, Cademartori y Rosso
(2017) [FF-042] analizan el impacto de MILA (Mercado Integrado
Latinoamericano) sobre los indicadores de la BCS, BVC (Colombia)
y BVL (Perú) en 2008-2013, encontrando cambios en rentabilidad,
riesgo, correlación y volumen entre los tres mercados. La
integración regional es relevante para esta tesis porque
proporciona un canal adicional de arbitraje entre Chile y
Colombia/Perú, que opera junto al arbitraje Chile-Estados Unidos
vía ETF cross-listed. Jara y Naudon (2024) [FF-046] ofrecen una
visión de política del Banco Central sobre la evolución del
sistema financiero chileno, con énfasis en el rol de los bancos,
las AFPs y el mercado de capitales.

Sobre la prima de riesgo, el paper de *Country Risk Premium: The
case of Chile* [FF-047] estima una prima promedio de ~5,3% sobre
1993-2020, usando dos metodologías. Esta cifra es la referencia
operativa para el capítulo 4 y para interpretar los alphas de
Jensen estimados en el capítulo 6. La prima de riesgo histórica
de Chile es elevada respecto a países desarrollados, lo que
incrementa la prima esperada en el factor Mkt-RF y reduce el
"techo" de alpha que un gestor activo puede capturar de forma
sostenible.

Una pieza complementaria que la literatura ha explorado menos
—y que la tesis contribuye a llenar— es el vínculo entre la
microestructura de la BCS y la eficiencia del arbitraje de los
ETFs listados localmente. La evidencia de *Anatomy of Intraday
Volatility* (2022) [FF-044] sobre la acentuación de la
volatilidad al cierre sugiere que el arbitraje al final de la
sesión puede ser menos eficiente que en mercados con subastas
de cierre formales, lo que afectaría la velocidad con que el
precio de los ETF BCS se ajusta a su NAV. Este es un canal
microestructural específico que la presente tesis captura
empíricamente al comparar el tracking error y las alphas
estimadas de los ETF BCS con sus contrapartes NYSE/LSE, sin que
sea modelado explícitamente en la literatura previa de asset
pricing con foco Chile. La hipótesis operativa que la tesis
explora —y que será testeada en el capítulo 6— es que esta
ineficiencia microestructural sistemática de la BCS se traduce
en alphas estimadas más bajas y más ruidosas, en línea con la
H1 sobre el diferencial jurisdiccional.

## 3.6 Síntesis y posicionamiento

La revisión de literatura permite posicionar la tesis con
precisión. En el Eje A, la tesis se inserta en la tradición
factorial de Fama-French extendida por Carhart y, en menor
medida, Hou-Xue-Zhang. La elección de los modelos CAPM, FF3F,
Carhart 4F y FF5F como especificaciones alternativas es
operativa: cada uno representa un incremento en la complejidad
del factor set, y la comparación de su ajuste permite identificar
qué tan robustas son las exposiciones factoriales en el sub-universo
chileno. En el Eje B, la tesis se apoya en la evidencia específica
de Cakici et al. sobre el momentum en Chile para motivar la H3:
el hecho de que el momentum sea estadísticamente significativo
en Chile (Cakici, Tang y Yan 2016) pero débil en otros EM
sugiere que la presencia de momentum en ETF Chile-pesado puede
ser idiosincrásica y no sistemática. En el Eje C, la tesis toma la
literatura de arbitraje de ETF como explicación microestructural
del tracking error esperado y de las diferencias de ajuste entre
BCS y NYSE/LSE. Las predicciones son claras: mayor tracking
error BCS, alphas más ruidosas, y menor ajuste factorial.

En el Eje D, la tesis usa el "smart beta mirage" de Huang, Song
y Xiang para motivar la H2 y se apoya en Harvey-Liu-Zhu para
exigir rigor estadístico en los tests factoriales (t ≥ 3,0
como umbral de credibilidad). En el Eje E, la tesis conecta con
la literatura local sobre la BCS y los AFPs para contextualizar
los datos: la asimetría geográfica en la producción académica
(chile tiene menos papers en *top-5 journals* que Brasil o
México) hace que la contribución de la tesis sea especialmente
valiosa.

La contribución específica de la tesis es triple. Primero,
aplica por primera vez los modelos factoriales completos (CAPM +
FF3F + FF5F + Carhart 4F) a un universo efectivo de 19 ETF con foco
Chile (12 NYSE/LSE + 7 BCS de un universo candidato de 24 — 5 BCS no
descargables), con factores EM de Kenneth French. Segundo, testea el
"diferencial jurisdiccional" —la hipótesis de
que la BCS, con menos arbitraje y mayor tracking error, produce
estimaciones factoriales más ruidosas y alphas más bajos.
Tercero, testea el "smart beta mirage" en el sub-universo
chileno y mide la significancia del momentum en ETF con foco
Chile. Estas tres contribuciones, en su conjunto, no tienen un
equivalente directo en la literatura existente.

---

## Notas de capítulo 3 (no entran en el conteo de 3.000 palabras)

- Citas en el cuerpo: 32 papers, todos en estado `VERIFICADO` o
  `VERIFICADO-PARCIAL` en `sources_log.md`.
- Cobertura por capa:
  - Capa 1 (fundacionales): FF-001, FF-002, FF-003, FF-005, FF-006,
    FF-007, FF-008, FF-009, FF-012, FF-013, FF-014, FF-015, FF-016,
    FF-017, FF-018.
  - Capa 2 (ETF/arbitraje): FF-019, FF-020, FF-021, FF-022, FF-023,
    FF-024, FF-025, FF-026.
  - Capa 3 (EM/LATAM): FF-027, FF-028, FF-029, FF-030, FF-031, FF-032,
    FF-033, FF-034.
  - Capa 4 (smart beta): FF-010, FF-035, FF-036, FF-037, FF-038,
    FF-039, FF-040, FF-041.
  - Capa 5 (Chile/BCS): FF-042, FF-043, FF-044, FF-045, FF-046, FF-047.
- Se citan en el cuerpo algunos autores sin ID propio (Jegadeesh-Titman
  1993) cuando ya están referenciados bajo un ID que los incluye
  (FF-013 = Jegadeesh-Titman 1993).
- En la versión final, se agregará una nota sobre la dificultad de
  encontrar papers publicados en *top-5 journals* que usen la BCS
  como muestra primaria; la mayoría de los estudios publicados sobre
  Chile son de economía más que de *asset pricing* estricto. Esta
  brecha es justamente lo que la tesis contribuye a llenar.
- Black, Jensen y Scholes (1972) [FF-016] y Fama-MacBeth (1973)
  [FF-017] se citan en el capítulo 2 (Marco Teórico) pero se
  referencian explícitamente aquí en el Eje A.
