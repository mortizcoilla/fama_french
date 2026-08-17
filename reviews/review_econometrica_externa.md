# Revisión econométrica externa — "El factor que divide a Chile"

**Reviewer:** análisis independiente solicitado por el autor
**Fecha:** 2026-08-05
**Material revisado:** `deliverables/working_paper.html` (v4.4),
`deliverables/notebook_reproducible.ipynb`, `working/chapters/05, 06, 08`,
`working/cycles/cycle_6_phd_review/audit_econometria.md`, y los CSV de
`working/data/processed/` (regresiones, diagnósticos, GRS, H1-H3, GMM,
métricas, robustez cambiaria).

**Veredicto general:** el diseño general (factores EM de Kenneth French,
OLS-HAC con regla de Newey-West, test GRS, Welch + Mann-Whitney como
robustez) es estándar y defendible. Sin embargo, hay **tres errores de
severidad P0** que la auditoría del cycle 6 no detectó — uno de ellos
invierte la conclusión de la robustez cambiaria (§8.4) y, con ella, la
interpretación del hallazgo principal (H1) — más una capa de
inconsistencias entre lo que el pipeline calcula y lo que los textos
reportan, y un notebook entregable que no es ejecutable ni está
actualizado con los fixes del cycle 6.

---

## 🔴 P0 — Errores que cambian conclusiones

### P0-1. Error de signo en la conversión cambiaria de §8.4 (la robustez de H1 está al revés)

**El error.** Cap 8 §8.4, el HTML (L958) y el notebook (celda 23)
documentan la conversión a USD como:

```
r_USD = r_CLP_nativo + r_USDCLP        ← INCORRECTO
```

`CLP=X` de Yahoo cotiza **CLP por USD** (sube cuando el peso se
deprecia: 514 → 925 en el período, ~80% de depreciación acumulada,
según el propio texto). Para un inversionista en USD, el retorno de un
activo en CLP es:

```
r_USD = (1 + r_CLP) / (1 + r_USDCLP) − 1  ≈  r_CLP − r_USDCLP
```

Cuando el peso se deprecia, el inversionista USD **pierde**, no gana.
Sumar `r_USDCLP` agrega un drift positivo de ~0,4-0,5%/mes a la serie y
le cambia el signo a la exposición cambiaria.

**Las pruebas internas de que está mal:**

1. La tabla de §8.4 reporta IT NOW IPSA: CLP nativo = 0,58%/mes,
   "USD-equivalente" = 1,04%/mes. Es **imposible** que el retorno en
   USD sea mayor que el retorno en CLP en un período de depreciación
   del peso del 80%. El correcto es ≈ 0,58 − 0,46 ≈ **0,12%/mes**.
2. El propio párrafo siguiente del capítulo dice *"la mayor parte del
   retorno en CLP se cancela con la depreciación del peso"* — la
   narrativa describe el signo correcto, pero la tabla muestra lo
   contrario. Nadie notó la contradicción.
3. La regresión reporta un "alpha USD-equivalente" de **+8,20%/año
   significativo (p=0,036)** para IT NOW IPSA: un artefacto del drift
   agregado. Con el signo correcto, el alpha USD de IT NOW ≈ −0,5%/mes
   ≈ −6%/año, muy cercano al de ECH-USD (−6,87%/año), como cabe
   esperar de dos vehículos sobre equity chilena.

**La implicancia que duele.** La β Mkt-RF reportada del "USD-equiv" es
0,11 vs 0,585 en CLP. Bajo la (incorrecta) suma, β_reportada =
β_CLP + β_FX ⇒ β_FX = 0,11 − 0,585 = −0,47. Con el signo correcto:

```
β_USD = β_CLP − β_FX = 0,585 + 0,473 ≈ 1,06  ≈  β de ECH-USD (0,99)
```

Es decir, **convertido correctamente a USD, el ETF chileno listado en
BCS tiene esencialmente la misma beta al factor EM que el ECH listado
en NYSE**: el diferencial de la H1 en el par controlado por subyacente
**sí es, en gran parte, un artefacto de la moneda de denominación** —
exactamente lo contrario de lo que §8.4 concluye ("La H1 sobrevive el
test de robustez cambiaria", HTML L971).

**Fix obligatorio:**
1. Corregir la fórmula a `r_USD = (1+r_CLP)/(1+r_USDCLP) − 1` en
   `07_analysis.py` §15 y notebook celda 23.
2. Re-correr y reescribir §8.4, el hero del HTML (L801: "1,01 USD"),
   la FIG 8.1 y su caption, y el cap 6 §6.3.
3. Reformular la conclusión de H1: el diferencial 0,761 en moneda
   nativa mezcla (a) denominación cambiaria y (b) fricciones
   jurisdiccionales reales (liquidez, horario, stale pricing — ver
   P1-2). Descomponer ambas es, de hecho, una contribución más
   interesante que el número crudo.

> Nota: la auditoría del cycle 6 verificó "no look-ahead" en esta
> sección pero no verificó el **signo** ni la **capitalización
> compuesta**. Es el tipo de error que un referee de journal detecta en
> la primera lectura de la tabla.

---

### P0-2. La tasa libre de riesgo implementada contradice el capítulo 5 (afecta H2)

Cap 5 §5.1 promete: *"para los ETF BCS, el retorno libre de riesgo es
la tasa de los depósitos a plazo del Banco Central de Chile a 30 días,
expresada en CLP"*. Lo implementado (notebook celda §6, `07_analysis.py`)
resta **la misma `RF` de Kenneth French (T-bill USA, en USD) a todos
los ETF**, incluidos los retornos en CLP de los BCS.

Consecuencia cuantitativa: la tasa CLP promedió varios puntos sobre la
USD en 2013-2026. El exceso de retorno de los BCS está **sobrestimado
en ~2-4%/año**, lo que alimenta directamente el resultado estrella de
la H2 (alpha FF5F BCS = +4,11%/año). Es muy posible que, con la tasa
CLP correcta (o convirtiendo todo a USD y usando RF USD
consistentemente), el alpha BCS medio se reduzca a ~1-2%/año y la H2
pase de "refutada al 10%" a "no concluyente".

**Fix:** elegir UNA de las dos convenciones coherentes y aplicarla a
todo el pipeline:
- **Opción A (recomendada):** convertir todos los retornos BCS a USD
  (con la fórmula corregida de P0-1) y usar la RF USD de KF para todos.
- **Opción B:** retornos en moneda nativa, RF local de cada jurisdicción
  (CLP: ICP/dps 30 días del BCCh, que además hay que descargar y
  documentar como fuente).
Y corregir el texto de §5.1 para que describa lo que efectivamente se
hace.

---

### P0-3. La Tabla 6.1 del capítulo 6 no coincide con los datos del pipeline

Contrasté la Tabla 6.1 ("Promedios de coeficientes por grupo y modelo")
contra `etf_regressions.csv` (76 regresiones). Las betas cuadran, pero
**los R² y varios alphas no corresponden a ninguna salida del pipeline
actual**:

| Celda de la Tabla 6.1 | Valor reportado | Valor real (media del CSV) |
|---|---|---|
| R² CAPM NYSE/LSE | 0,10 | **0,66** (rango 0,15–0,98) |
| R² CAPM BCS | 0,05 | **0,14** |
| R² FF5F NYSE/LSE | 0,25 | **0,70** |
| R² FF5F BCS | 0,15 | **0,18** (OK aprox.) |
| α CAPM BCS (%/m) | 0,07 | **0,39** |
| α FF3F BCS (%/m) | 0,07 | **0,41** |
| α Carhart BCS (%/m) | 0,08 | **0,35** |
| α CAPM NYSE/LSE (%/m) | +0,02 | **−0,02** (signo invertido) |

Solo la columna FF5F y las betas son correctas; el resto parece venir
de un run antiguo con otro tratamiento de unidades. Además, el párrafo
6.1 afirma que "el Jarque-Bera rechaza normalidad en **todas** las
regresiones (p < 0,001)" — falso: `regression_diagnostics.csv` muestra
JB p = 0,71 (ILF FF3F), 0,98 (IEMG Carhart), 0,99 (FRDM), 0,83
(BCS-11), 0,69 (IT NOW CAPM), etc. Rechaza en la mayoría, no en todas.

**Fix:** regenerar la Tabla 6.1 y el párrafo de JB programáticamente
desde los CSV (ideal: que el script que construye el DOCX/HTML lea los
CSV y no tenga números hardcodeados).

---

## 🟠 P1 — Problemas econométricos de diseño e inferencia

### P1-1. Precios "stale" en BCS: la beta baja puede ser mecánica, no jurisdiccional

`etf_metrics.csv` delata el problema:

| ETF | Vol anual | β Mkt-RF (CAPM) | R² CAPM |
|---|---|---|---|
| BCS-03 IT NOW Chile Dividend | **1,14%** | −0,001 | 0,0005 |
| BCS-04 Singular Chile Corp | **3,95%** | 0,050 | 0,049 |
| (referencia: ECH-USD) | 24,6% | 0,99 | 0,47 |

Ningún fondo de equity chileno tiene volatilidad anual de 1,1%: son
series con precios repetidos (sin transacciones o NAV publicado con
rezago). El *thin trading* sesga las betas hacia cero mecánicamente
(Dimson 1979; Scholes-Williams 1977). Estos dos ETF (más BCS-11, ver
P1-3) arrastran la media de β BCS a 0,23. **El tamaño del efecto H1
está inflado por microestructura.**

Síntomas adicionales no discutidos en la tesis: Treynor de BCS-03 =
**−1583** (división por β≈0) y su alpha CAPM "significativo" (t=3,25),
que es simplemente su carry de dividendos cuando β≈0.

**Fix:** (a) reportar una tabla de calidad de datos (% de retornos
cero por ETF); (b) estimar **betas de Dimson** (suma de betas con 1-2
leads/lags del factor de mercado) como especificación principal o de
robustez para los BCS; (c) considerar excluir BCS-03 o tratarlo como
fondo de renta fija/deuda.

### P1-2. Inferencia de H1/H2 sobre coeficientes estimados: SEs subestimados

Los t-tests de H1/H2 tratan las betas/alphas estimados como datos
independientes. Problema: los errores de estimación están
**correlacionados transversalmente** (todos los ETF comparten las
mismas realizaciones de los factores en los mismos meses), lo que
subestima los errores estándar y sobreestima t=5,78. La dirección del
resultado H1 seguramente sobrevive (la magnitud es enorme), pero el
p-value exacto no es defendible tal cual.

**Fix:** Fama-MacBeth con corrección de Shanken, o bootstrap por
bloques temporales (como el bootstrap que ya hicieron para el IC de
H3 — extender ese enfoque a H1 y H2 es barato y coherente).

### P1-3. El universo mezcla clases de activos

BCS-11 Singular Global Corp tiene β Mkt-RF = **−0,31 (t = −5,8)**: es
un fondo de bonos corporativos. Meter un fondo de renta fija en tests
de factores de equity (FF5F) y en los promedios de H1/H2 contamina
ambos grupos. **Fix:** segmentar por clase de activo o excluirlo de
los contrastes de equity, declarándolo explícitamente.

### P1-4. Test binomial de H3 en el HTML: p-value incorrecto

El HTML (L851) reporta "binomial test p ≈ 0,0039" para 7/9 ETF con
t<0. El valor correcto a dos colas (y el que está en
`h1_h2_h3_tests.csv`) es **p = 0,1797** (46/512 × 2). Con el valor
correcto, el test de signos **no rechaza** al 5%, lo que matiza la
afirmación de "anti-momentum robusto": la evidencia descansa
enteramente en el t-test paramétrico sobre n=9 observaciones
correlacionadas (ver P1-2). Reportar ambos con honestidad.

### P1-5. GRS: el "fix" del cycle 6 va contra el estándar, y además no se propagó

Dos problemas:

1. **Fondo:** el audit cambió `ddof=K+1` → `ddof=1` en la covarianza
   de residuos afirmando que es el "estándar GRS 1989". Es al revés:
   GRS (1989) y Cochrane (2005, cap. 12) usan el estimador insesgado
   con divisor **T−K−1**, que es exactamente `np.cov(ddof=K+1)` — el
   código original del notebook era el correcto. El impacto numérico
   es pequeño (rechaza igual), pero la justificación escrita en el
   audit y el README es incorrecta y debe corregirse.
2. **Propagación:** `grs_test.csv` y la Tabla 6.2 del capítulo 6 siguen
   mostrando los valores **antiguos** (3,29/2,70/3,03/2,45), mientras
   el audit reporta los "nuevos" (3,36/2,87/3,30/2,73). Los
   entregables se contradicen entre sí.

Además, en la implementación, la covarianza de factores Ω se calcula
con `np.cov(X.values)` donde X **incluye la columna de constantes**
(matriz singular rescatada por `pinv`). Funciona por accidente
numérico, pero debe excluirse la constante.

**Fix:** volver a `ddof=K+1` (o justificar explícitamente el MLE),
corregir el texto del audit/README, excluir la constante de Ω, y
regenerar CSV + tabla para que todos los entregables muestren el mismo
número.

### P1-6. GRS con T=50 y N=19: Σ mal condicionada

El GRS usa la intersección estricta de fechas: T=50 meses para N=19
ETF. Estimar una covarianza residual de 19×19 (190 parámetros) con 50
observaciones deja a Σ cerca de la singularidad (de hecho T−K−1 = 44
grados de libertad efectivos para 19 series). El test sigue siendo
válido formalmente (T > N+K), pero los F son frágiles.

**Fix:** reportar el número de condición de Σ; implementar el GRS por
sub-universo (7 BCS y 12 NYSE/LSE) que el cap 5 §5.3 **promete y nunca
se entrega**; considerar el test de α conjunto robusto de
Gibbons-Ross-Shanken con covarianza HAC o el test de
Barillas-Kanen-Shanken para comparar modelos anidados.

---

## 🟡 P2 — Consistencia, promesas no cumplidas y reproducibilidad

### P2-1. El notebook entregable no es reproducible y está desactualizado

- **No ejecuta de arriba abajo:** la celda de descarga de factores usa
  `Path` antes de importarlo (el import está en la celda 5); la celda
  de Yahoo usa `OUT`/`WS` antes de definirlos; `emmom` se referencia a
  sí misma dentro de su propia asignación
  (`rename(columns={emmom.columns[0]: ...})`) → `NameError` en una
  ejecución limpia.
- **Rutas obsoletas:** apunta a `C:\Users\morti\.mavis\workspace\...`,
  no al workspace actual.
- **Contradice el fix P0 del cycle 6:** el resumen final (celda 10)
  sigue diciendo "H3: p=0,114, CONFIRMADA (momentum no significativo)"
  — la conclusión vieja. El audit afirma "Notebook cell-19 markdown
  corregido", pero el notebook en `deliverables/` no fue regenerado.
- **Título viejo:** "Fama-French en ETF con foco Chile" (el título que
  el autor mismo descartó).
- **Estructura fantasma:** el índice promete "12 métricas" (computa 5)
  y una sección "Robustez GMM" que no existe en el notebook.

**Fix:** reordenar imports, parametrizar rutas (`Path.cwd()` o
`%env`), regenerar outputs ejecutando el notebook limpio
(`jupyter nbconvert --execute`), y sincronizar el resumen con la v4.4.

### P2-2. El capítulo 5 promete análisis que nunca se entregan

| Promesa (cap 5) | Estado |
|---|---|
| GRS por sub-universo (§5.3) | No implementado |
| Test de cartera mimic UMD por terciles 12-2 (§5.4.3) | No implementado |
| H2 como Δα pre/post-listing con Mann-Whitney (§5.4.2) | Reformulada en cap 6, pero cap 5 nunca se actualizó |
| H1 con "varianza agrupada" (§5.4.1) | Implementado con Welch (mejor, pero el texto miente) |
| 12 métricas con upside/downside capture (§5.5) | Faltan 2 de 12; el tracking error se calcula contra el factor EM, no contra el benchmark declarado (ECH: TE=18%/año, imposible contra su índice) |
| Robustez: fecha común 2017+, constantes trimestrales, terciles de AUM, exclusión COVID, rolling 36/48/60m (§5.7) | Ninguno implementado en el pipeline |

**Fix:** o se implementan (varios son baratos) o se reescribe el cap 5
para que prometa exactamente lo que el cap 6 entrega. Un referee trata
cada promesa incumplida como una falta.

### P2-3. Multiple testing: bien diagnosticado, mal ubicado

El cap 8 §8.2 discute honestamente Bonferroni/Holm (H1 Mkt-RF y H3
LATAM sobreviven; H2 y H1-HML no). Pero las **decisiones** del cap 6 y
del HTML se toman al 5%/10% sin corrección. **Fix:** añadir a la Tabla
6.6 una columna "¿sobrevive Holm?" para que el lector no tenga que
llegar al cap 8 para recalibrar.

### P2-4. Detalles menores

- "Jensen's α" se usa para el alpha del FF5F (métricas y cap 5 §5.5
  punto 5); estrictamente Jensen es CAPM. Renombrar a "alpha
  multifactorial" salvo en CAPM.
- Alineación de fines de mes: los cierres de Santiago y NYSE no
  coinciden en feriados; documentar que se usa `MonthEnd` de pandas
  (imputa el último día calendario, no el último día hábil común) y
  cuantificar el desfase máximo.
- Anualización ×12 y ×√12 aritmética: estándar, pero declararlo una
  vez en metodología.
- Cap 6 §6.5: "bajo H0, la media de los t-estadísticos debería ser 0"
  sigue siendo imprecisa (bajo H0 es la media de los β la que tiene
  esperanza 0; la distribución de la media de t-stats correlacionados
  no es t con n−1 gl). El audit lo marcó como P2-03 "pendiente":
  sigue pendiente.

---

## ✅ Lo que está bien (para que conste)

- Elección de factores EM (no US) correcta y bien justificada (§2.9).
- Regla de bandwidth Newey-West `⌊4(T/100)^(2/9)⌋` correctamente
  aplicada; verificación de robustez del bandwidth (aunque su lectura
  es trivial: HAC no mueve los puntos estimados).
- Manejo de `-99.99` → NaN en los factores KF.
- Honestidad sobre GMM exactamente identificado (J≡0, GMM=OLS) — raro
  y valioso verlo declarado así.
- Welch + Mann-Whitney como doble contrastación en H1/H2; IC bootstrap
  en H3.
- Discusión de sample selection (5 BCS faltantes) con análisis de
  dirección del sesgo.
- VIF verificado empíricamente (<2 en los 5 factores).

---

## 🚀 Mejoras y contribuciones posibles (en orden de valor/esfuerzo)

1. **Descomposición del diferencial H1 (contribución central nueva).**
   Con el fix P0-1, el diferencial de beta se descompone en
   *denominación cambiaria* vs *fricción jurisdiccional residual*
   (liquidez, horario, formación de precios). Cuantificar esa
   descomposición es más publicable que el número crudo actual — y
   cambia el titular de la tesis de "el factor divide" a "cuánto de la
   división es moneda y cuánto es mercado".
2. **Betas de Dimson / corrección por nonsynchronous trading** para
   los BCS. Cuantificar cuánto del β=0,23 es stale pricing es,
   por sí solo, una contribución empírica sobre microestructura de la
   BCS (literatura escasa para Chile).
3. **Pipeline en moneda común end-to-end** (todo en USD, RF USD): la
   especificación limpia que la literatura espera, y elimina de raíz
   P0-1 y P0-2.
4. **Fama-MacBeth + Shanken** (o bootstrap por bloques) para la
   inferencia transversal de H1/H2/H3 — responde P1-2 con el estándar
   de la literatura.
5. **GMM sobre-identificado de verdad:** instrumentos con rezagos de
   factores y variables macro (VIX, term spread), con J-test
   interpretable — ya lo tienen delineado en §8.2; implementarlo
   convierte una limitación confesada en una sección de resultados.
6. **Robustez temporal:** rolling betas 36m y GRS rodante; test de
   quiebre estructural (Bai-Perron) en las betas BCS post-2019
   (estallido social + pandemia + retiros de AFP son candidatos
   naturales de quiebre, y nadie en la literatura de ETF chilenos lo
   ha hecho).
7. **Factores adicionales:** FF5F+Mom (6F) y q-factor (Hou-Xue-Zhang),
   ya citado [FF-014] pero nunca estimado; con un factor mundial o US
   para los ETF Singular con subyacente no-EM (NASDAQ 100, Global
   Equities), cuyos "alphas" de +10-14%/año son probablemente
   misspecification, no mirage invertido.
8. **Tabla de calidad de datos:** % de retornos cero, AUM, spread y
   volumen por ETF — insumo que justifica exclusiones y blinda la
   sección de datos ante un referee.
9. **H2 replicando de verdad a Huang-Song-Xiang:** alphas del índice
   subyacente pre-listing vs post-listing (los índices S&P/CLX tienen
   historia pública), en vez de la reformulación transversal.
10. **H3 con portafolios ordenados** (terciles 12-2, como promete
    §5.4.3) y netos de costos (TER + slippage), para ver si el
    anti-momentum es explotable o solo estadístico.

---

## Prioridad de ejecución sugerida

| Orden | Acción | Severidad |
|---|---|---|
| 1 | Corregir signo conversión USD y re-correr §8.4 + reescribir conclusión H1 | P0 |
| 2 | Homogeneizar RF (convención A o B) y re-correr H2 | P0 |
| 3 | Regenerar Tabla 6.1 + párrafo JB desde CSV | P0 (reporte) |
| 4 | Regenerar notebook: ejecutable, rutas, resumen H3 v4.4 | P1 (reproducibilidad) |
| 5 | Tabla calidad de datos + Dimson betas + decisión sobre BCS-03/BCS-11 | P1 |
| 6 | Revertir/justificar ddof en GRS y propagar un único set de valores | P1 |
| 7 | Corregir binomial p=0,1797 en HTML; columna Holm en Tabla 6.6 | P1/P2 |
| 8 | Alinear cap 5 con lo entregado (o implementar lo prometido) | P2 |
