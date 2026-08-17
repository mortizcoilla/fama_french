# Capítulo 2 — Marco Teórico

> **Palabras (cuerpo principal):** ~2.500
> **Citas referenciadas (en `sources_log.md`):** FF-001, FF-002, FF-003,
>   FF-004, FF-005, FF-006, FF-007, FF-008, FF-009, FF-010, FF-011
> **Estado:** Draft ciclo 1. Pendiente revisión técnica y consistencia
> con capítulos 3, 5 y 6.

---

## 2.1 Teoría de portafolios y el Capital Asset Pricing Model (CAPM)

El punto de partida del *asset pricing* moderno es la teoría de
selección de portafolios de Markowitz (1952), que formaliza el
problema de un inversionista averso al riesgo que elige combinaciones
de activos para maximizar la esperanza de utilidad subjectiva de la
riqueza final. Bajo el supuesto adicional de que las preferencias se
representan por la esperanza y la varianza de los retornos —la
hipótesis de utilidad *cuadrática* o de distribución normal— la
combinación óptima entre un activo libre de riesgo y un portafolio
riesgoso de mínima varianza para un nivel dado de retorno esperado
define la *línea de mercado de capitales* (CML, *Capital Market Line*).
Esta línea, sin embargo, no entrega la relación riesgo-retorno para
activos individuales.

Esa extensión la entregan, en paralelo y de forma independiente, tres
papers seminales publicados en 1964-1966. Sharpe (1964) introduce el
*Capital Asset Pricing Model* (CAPM) y demuestra que, en equilibrio
competitivo con inversionistas que toman precios como dados y pueden
prestar y endeudarse al mismo tipo libre de riesgo, los retornos
esperados de los activos se relacionan linealmente con su covarianza
respecto del portafolio de mercado [FF-001]. La relación es la
*línea de mercado de valores* (SML, *Security Market Line*):

$$
\mathbb{E}[R_i] = R_f + \beta_i \cdot (\mathbb{E}[R_m] - R_f),
\quad \text{donde} \quad
\beta_i = \frac{\mathrm{Cov}(R_i, R_m)}{\mathrm{Var}(R_m)}.
$$

La misma derivación, con énfasis en la valoración de activos riesgosos
y la selección de portafolios, fue realizada por Lintner (1965), quien
introduce además el concepto de *costo de equity* como el retorno
esperado ajustado por riesgo sistemático [FF-002]. Mossin (1966) cerró
el trío con una demostración basada en la teoría del equilibrio
general Arrow-Debreu, mostrando que las relaciones de equilibrio
implican la existencia de una "línea de mercado" que relaciona el
rendimiento esperado por unidad monetaria con la desviación estándar
[FF-003].

La crítica más influyente al CAPM es la de Roll (1977) [FF-012], que
argumenta que la verificación empírica del modelo es esencialmente
imposible porque requiere observar el verdadero portafolio de mercado,
que en la práctica es inobservable (en la BCS, en NYSE o en cualquier
otra plaza). El argumento de Roll tiene dos pasos: (1) cualquier
portafolio mean-variance efficient satisface el CAPM exactamente, y
(2) el portafolio de mercado verdadero incluye todos los activos con
valor, no sólo los transados en bolsa, por lo que es inobservable.
Esta crítica no invalida el modelo como construcción teórica, pero
advierte que cualquier test empírico que use un proxy de mercado
puede confundir desviaciones del modelo con errores de medición del
proxy. Para esta tesis, la advertencia es importante: cuando se usa
un índice accionario chileno (IPSA) o uno regional (MSCI Latin
America) como proxy del "mercado relevante" de un ETF BCS, se está
testeando conjuntamente el CAPM y la adecuación del proxy.

## 2.2 La Teoría de Arbitraje (APT) y la base multifactor

Una alternativa al CAPM que no requiere identificar el portafolio de
mercado es la *Teoría de Arbitraje* (APT, *Arbitrage Pricing Theory*)
de Ross (1976). Bajo el supuesto de que los retornos se generan por
un proceso lineal de K factores comunes más un componente idiosincrático
—y de que existen suficientes activos para construir portafolios
diversificados que eliminen el riesgo idiosincrático— la ausencia de
arbitraje implica que los retornos esperados satisfacen una relación
aproximadamente lineal con las betas respecto de cada factor [FF-004]:

$$
\mathbb{E}[R_i] \approx R_f + \sum_{k=1}^{K} \beta_{i,k} \cdot \lambda_k,
$$

donde $\lambda_k$ es la prima de riesgo del factor $k$. La diferencia
operativa con el CAPM es fundamental: la APT no exige que el portafolio
de mercado sea eficiente, no requiere normalidad de los retornos y
admite una rica variedad de factores. La APT no especifica cuáles son
esos factores, sólo que existen y que el arbitraje los mantiene
linealmente relacionados con los retornos esperados. Esta indeterminación
abrió, en las décadas siguientes, una agenda empírica orientada a
identificar los factores relevantes.

## 2.3 El modelo de tres factores de Fama y French (FF3F)

El primer contendiente serio en esa agenda fue el *modelo de tres
factores* de Fama y French (1993), que añade al CAPM dos factores
construidos a partir de características fundamentales de las empresas
[FF-005]. El primer factor es la prima de mercado, ya presente en el
CAPM:

$$
Mkt\text{-}RF = R_m - R_f.
$$

El segundo es el factor *tamaño*, definido como la diferencia de
retorno entre un portafolio de empresas pequeñas (S, *small*) y uno
de empresas grandes (B, *big*):

$$
SMB = \tfrac{1}{3}(S_V + S_N + S_G) - \tfrac{1}{3}(B_V + B_N + B_G),
$$

donde $V$, $N$, $G$ denotan portafolios ordenados por razón
book-to-market alta, neutra o baja. El tercero es el factor *valor*,
definido como el spread entre empresas de alto y bajo book-to-market:

$$
HML = \tfrac{1}{2}(S_V + B_V) - \tfrac{1}{2}(S_G + B_G).
$$

La regresión canónica del FF3F para el retorno en exceso de un activo
$i$ en el momento $t$ es:

$$
R_{i,t} - R_{f,t} = \alpha_i + \beta_{i,M}(Mkt\text{-}RF)_t + \beta_{i,S} \, SMB_t + \beta_{i,H} \, HML_t + \varepsilon_{i,t}.
$$

Fama y French (1993) muestran que SMB y HML capturan anomalías
persistentes en los retornos de corte transversal —en particular, la
llamada *value premium* (empresas con alto book-to-market obtienen
retornos esperados más altos que la predicción del CAPM) y la *size
premium* (empresas pequeñas tienen retornos esperados más altos que
las grandes, controlando por book-to-market). Para esta tesis, el
punto crucial es que SMB y HML no son simplemente *controles*: son
factores económicos que cualquier modelo de formación de precios de
ETF debe recuperar, y su magnitud y significancia son diagnóstico de
la calidad del arbitraje.

## 2.4 El modelo de cuatro factores de Carhart

La persistencia de los retornos accionarios a 6-12 meses —el llamado
*efecto momentum* documentado por Jegadeesh y Titman (1993) [FF-013]—
no es capturada por el FF3F. Carhart (1997) propuso extender el FF3F
con un cuarto factor, el portafolio de *up-minus-down* (UMD) o
*winners-minus-losers* (WML), construido comprándose el tercil
superior y vendiéndose el tercil inferior según el retorno de los 12
meses anteriores, excluyendo el último mes [FF-006]:

$$
UMD_t = \tfrac{1}{2}(\text{Small Winner} + \text{Big Winner})
       - \tfrac{1}{2}(\text{Small Loser} + \text{Big Loser}).
$$

La regresión de Carhart añade $\beta_{i,U} \cdot UMD_t$ a la derecha
de la ecuación. El paper de Carhart, además de introducir el cuarto
factor, mostró que la persistencia en los retornos de fondos mutuos
que motivaba la hipótesis de "managers hábiles" desaparece casi
totalmente cuando se controla por los cuatro factores —un hallazgo
relevante para esta tesis, porque anticipa que cualquier evaluación de
"alpha" de un ETF que ignore UMD probablemente sobreestime la
contribución del gestor a la performance. Nótese que la literatura
reciente (Fama-French 2015, Hou-Xue-Zhang 2015) [FF-014] ha
cuestionado si momentum es un factor separado o una manifestación de
un comportamiento subyacente distinto, pero operativamente UMD se
mantiene como el quinto factor relevante en la mayoría de las
especificaciones multifactor.

## 2.5 El modelo de cinco factores de Fama y French (FF5F)

Fama y French (2015) propusieron un modelo de cinco factores que añade
a Mkt-RF, SMB y HML dos factores nuevos vinculados a las ideas de
"profitabilidad" e "inversión" presentes en la literatura de inversión
*quality* [FF-007]:

$$
RMW = \tfrac{1}{2}(\text{Small Robust} + \text{Big Robust})
     - \tfrac{1}{2}(\text{Small Weak} + \text{Big Weak}),
$$

$$
CMA = \tfrac{1}{2}(\text{Small Conservative} + \text{Big Conservative})
     - \tfrac{1}{2}(\text{Small Aggressive} + \text{Big Aggressive}),
$$

donde *Robust* y *Weak* son terciles según la rentabilidad operativa,
y *Conservative* y *Aggressive* según la tasa de inversión. La
regresión canónica es:

$$
R_{i,t} - R_{f,t} = \alpha_i + \beta_M (Mkt\text{-}RF) + \beta_S SMB + \beta_H HML + \beta_R RMW + \beta_C CMA + \varepsilon_{i,t}.
$$

El hallazgo clave de Fama y French (2015) es que, en corte transversal,
el modelo de cinco factores explica el alfa de los portafolios
ordenados por características que el FF3F no lograba explicar. La
implicación para esta tesis es operativa: al evaluar ETF, la elección
entre FF3F y FF5F no es neutra. Un ETF con tesis *value* en Chile o en
LATAM debería mostrar una beta HML positiva; un ETF con tesis
*quality* debería mostrar una beta RMW positiva. La significancia
estadística de estos coeficientes es diagnóstico de la presencia
efectiva del factor en el producto.

Un competidor relevante es el *q-factor model* de Hou, Xue y Zhang
(2015) [FF-014], que reemplaza HML por un factor de inversión
(representado por el crecimiento de los activos, I/A) y añade un
factor de rentabilidad esperada sobre el equity (ROE), recuperando
la capacidad explicativa de los mismos activos con una estructura
diferente. La elección entre FF5F y q-factor no es indiferente para
mercados emergentes: la construcción de ROE y de las variables de
inversión en empresas chilenas y latinoamericanas es sensible a las
normas contables locales y a la calidad de la información
financiera. En esta tesis se opta por el FF5F, más estándar y con
datos disponibles directamente en la Kenneth French Data Library
para mercados emergentes, pero se discute la robustez frente a
especificaciones alternativas en el capítulo 5.

## 2.6 Mecánica del ETF: arbitraje, creación, redención y tracking error

Un ETF es, técnicamente, un *open-end fund* o *unit investment trust*
con cotización bursátil. Lo que distingue a un ETF de un fondo mutuo
es, principalmente, su mecanismo de creación y redención *in-kind*,
típicamente a través de intermediarios especializados llamados
*Authorized Participants* (AP). Cuando la demanda por el ETF excede
la oferta en el mercado secundario, un AP entrega al emisor la
canasta de activos que replica el índice subyacente y recibe a cambio
un *creation unit* (generalmente 50.000 o 100.000 cuotas); cuando la
demanda cae, el AP devuelve la *creation unit* y recibe la canasta.
Este mecanismo es la fuente del arbitraje que mantiene el precio del
ETF cercano a su valor liquidativo (NAV, *Net Asset Value*).

El desvío entre la rentabilidad del ETF y la de su índice
subyacente se llama *tracking error* y admite una descomposición
estándar. La componente principal es la *comisión de administración*
(TER, *Total Expense Ratio*), que descuenta linealmente cada año. La
segunda es el costo de rebalanceo de la cartera réplica (cuando el
índice cambia de composición, el ETF incurre en costos de transacción).
La tercera es la diferencia entre el flujo de caja del ETF (que
ingresa al subyacente) y el del índice (puramente nocional). La
cuarta —y la más interesante para esta tesis— es la prima o descuento
*de mercado*: cuando el ETF cotiza persistentemente por encima o por
debajo de su NAV, el arbitraje in-kind no logra cerrar la diferencia,
lo que indica fricciones de mercado, problemas de inventario en los
AP, o un *mirage* de demanda por el factor (que Huang, Song y Xiang
vinculan al *smart beta*).

Una pieza histórica relevante para entender el rol del arbitraje es
el test del CAPM de Black, Jensen y Scholes (1972). En su estudio
sobre 1931-1965, los autores mostraron que, una vez ordenados los
activos en portafolios por beta estimada, el portafolio de baja beta
obtenía un retorno superior al predicho por el CAPM y el de alta
beta obtenía un retorno inferior. Su explicación más citada, que
años después sería confirmada en la línea de SMB, fue que el "beta
verdadero" estaba contaminado por la elección del índice proxy. La
conexión con los ETF es directa: cuando un ETF replica un índice y
su TER es bajo, el tracking error contra el proxy debería ser
mínimo; cuando el ETF replica un índice subyacente pero su NAV se
desvía persistentemente del precio, el problema no es de beta sino
de la calidad del arbitraje.

En mercados emergentes chicos —como la BCS, donde el número de AP y
la profundidad de inventario son menores que en NYSE— cabe esperar
un tracking error más alto, primas o descuentos más persistentes, y,
por tanto, alphas estimadas más ruidosas. Esta predicción es la
pista teórica de la H1. El dato que la BCS publica diariamente
sobre CFI (cuotas de fondos de inversión) y ETF en su boletín
bursátil —el cual se explotará en el capítulo 6— entrega evidencia
directa de cuán persistente es ese desvío.

## 2.7 Smart beta y factor investing: el "mirage"

El auge del *smart beta* desde 2010 produjo una proliferación de ETF
que replican carteras formadas por una o varias características
fundamentales (valor, momentum, baja volatilidad, calidad, tamaño).
La promesa comercial fue que la exposición sistemática a estos
factores entregaría alpha persistente por sobre los índices
ponderados por capitalización. Huang, Song y Xiang (2024)
documentan que, tras el lanzamiento de los ETF smart beta, la
rentabilidad ajustada por mercado de los índices underlying cae de
aproximadamente +3% anual *on paper* a entre -0,5% y -1% anual
[FF-010]. El fenómeno no se explica por variación de los premios
por factor, por *timing* estratégico de los emisores, ni por
rendimientos decrecientes a escala: la explicación que los autores
encuentran dominante es el *data mining* en la construcción de los
índices smart beta, que infla el backtest y atrae flujos que
deprimen la performance post-lanzamiento.

Para esta tesis, la implicación es directa. Si el "mirage" opera
globalmente, debería operar con mayor intensidad en jurisdicciones
con menos arbitraje, donde el efecto del data mining sobre los flujos
puede no corregirse rápidamente. Por tanto, los ETF smart beta
listados en BCS deberían mostrar un deterioro más marcado del alpha
que sus contrapartes NYSE/LSE. Esta es la H2 de la tesis. Operativamente,
se testea comparando el α de Jensen de cada ETF smart beta antes y
después de su fecha de cotización en su jurisdicción.

## 2.8 Síntesis y posicionamiento

El marco teórico que estructura la tesis es, entonces, una
concatenación natural. El CAPM entrega la línea base; la APT justifica
la expansión multifactor; FF3F, Carhart y FF5F especifican los
factores a testear; la teoría del ETF (creación/redención in-kind,
Authorized Participants, tracking error) explica los mecanismos de
arbitraje que sustentan o limitan la aplicación de los modelos
factoriales; y el "smart beta mirage" introduce la asimetría temporal
que es central para la H2. La operacionalización de este marco en
regresiones de series temporales, errores estándar HAC, GMM, GRS y
doce métricas de performance se desarrolla en el capítulo 5.

## 2.9 Datos de los factores: Emerging 5F y la opción EM de French

Para esta tesis se utiliza la *Kenneth R. French Data Library*,
disponible en `mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html`
[FF-011]. La elección de los factores *Emerging Markets 5 Factors*
(EM-FF5F) y del *Emerging Momentum Factor* (WML/UMD) por sobre los
clásicos US-FF5F responde a dos razones. Primera, la composición de
la muestra: el universo efectivo de 19 ETF con foco Chile (12 NYSE/LSE +
7 BCS) se construye sobre activos chilenos y, en menor medida,
latinoamericanos, no sobre el mercado accionario estadounidense. Los
factores EM están
explícitamente construidos sobre el agregado de 24 países emergentes,
entre los cuales Chile aparece desde el inicio de la serie, lo que
evita un mismatch entre el factor y los retornos que se pretende
explicar. Segunda, la cobertura temporal: los datos EM están
disponibles desde julio de 1989, lo que entrega observaciones
suficientes para la ventana 2010-2025 incluso si algunos ETF BCS
tienen series más cortas.

La construcción de los factores sigue el protocolo estándar de
French: SMB se calcula como el promedio de los retornos de los
nueve portafolios small menos el promedio de los nueve portafolios
big; HML es el spread entre valor (alto book-to-market) y crecimiento;
RMW y CMA siguen la misma lógica sobre terciles de rentabilidad
operativa e inversión, respectivamente. WML/UMD se construye sobre
el retorno acumulado de los meses t-12 a t-2, formando portafolios
*winner* y *loser* sobre esa señal rezagada. La decisión de usar
factores EM y no US es importante: si usáramos US-FF5F, los
coeficientes beta capturarían tanto la exposición real al factor
como la covarianza espuria con el mercado de Estados Unidos, y los
alphas estimadas estarían sistemáticamente sesgadas. Esta es una
de las razones por las que la literatura reciente prefiere factores
específicos por región cuando se analizan activos no-US.

---

## Notas de capítulo 2 (no entran en el conteo de 2.500 palabras)

- Ecuaciones escritas en notación LaTeX; el assembly final las
  procesará con KaTeX o MathJax si el destino es HTML.
- Citas en el cuerpo: FF-001 (Sharpe 1964), FF-002 (Lintner 1965),
  FF-003 (Mossin 1966), FF-004 (Ross 1976 APT), FF-005 (FF3F),
  FF-006 (Carhart 4F), FF-007 (FF5F), FF-008 (Newey-West 1987 HAC),
  FF-009 (GRS 1989), FF-010 (Huang-Song-Xiang 2024 Smart Beta Mirage),
  FF-011 (Kenneth French Data Library), FF-012 (Roll 1977),
  FF-013 (Jegadeesh-Titman 1993), FF-014 (Hou-Xue-Zhang 2015).
  Todas en estado `VERIFICADO` en `sources_log.md`.
- Black, Jensen y Scholes (1972) se menciona en el cuerpo; se
  referencia y verifica en ciclo 2 (capa 1, papers históricos).
- La sección 2.6 sobre mecánica del ETF se ampliará con Ben-David
  et al., Brown et al., Israeli et al., Glosten et al. en ciclo 2
  (literatura de arbitraje de ETF).
