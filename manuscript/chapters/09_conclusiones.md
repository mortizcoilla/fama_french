# Capítulo 9 — Conclusiones

> **Señalización del capítulo.**
> **Pregunta original de la tesis:** ¿existe un diferencial jurisdiccional
> en la performance ajustada por riesgo de los ETF BCS vs NYSE/LSE?
> **Respuesta en una frase:** el diferencial existe en la medición en CLP,
> pero se desvanece cuando la comparación se hace en la misma moneda —
> **el factor que divide a Chile es primero el peso (≈62% de la brecha de
> betas), y después la microestructura local (≈38%)**. **Por qué importa:**
> la tesis aporta (i) la primera descomposición cuantitativa moneda vs
> microestructura para ETF con foco Chile, (ii) la corrección de un sesgo
> de medición habitual en estudios cross-jurisdicción, y (iii) un veredicto
> matizado por hipótesis: H1 confirmada y reinterpretada, H2 no
> concluyente, H3 sugerente, GRS no rechazados.

## 9.1 Síntesis de los hallazgos

Esta tesis cuantitativa aplicó la familia de modelos factoriales de
Fama-French a un universo de 19 ETF sobre Latinoamérica y emergentes
(12 NYSE/LSE + 7 BCS), con datos mensuales 2010-2026 y factores EM de
Kenneth French, para testear tres hipótesis sobre la exposición
factorial, el smart beta mirage, y la significancia del momentum en
LATAM. La operacionalización econométrica sigue la metodología de
Newey-West (1987, 1994) y Gibbons-Ross-Shanken (1989), con 76
regresiones HAC, 12 métricas de performance, tests GRS por modelo y
sub-universo, y contrastes específicos para cada hipótesis con
corrección de Holm por testeo múltiple y bootstrap de bloques. Los
resultados que se reportan a continuación corresponden al pipeline
corregido del cycle 7 (`reviews/cycle_7_corrections.md`).

**Sobre la hipótesis H1** (exposición factorial BCS vs NYSE/LSE), los
resultados confirman la predicción en el factor Mkt-RF con solidez: β
media 0,995 para NYSE/LSE vs 0,238 para BCS (diferencia 0,756; t=5,75;
p=0,0008), sobreviviendo la corrección de Holm y con IC bootstrap 95%
[0,582; 0,874]. La H1 se refuta en SMB (p=0,0135, no sobrevive Holm) y
queda marginal en HML (p=0,0607). La contribución interpretativa central
es la **descomposición del diferencial**: al convertir los retornos BCS
a USD con la fórmula correcta, la beta del IT NOW IPSA sube a 1,040 —
prácticamente idéntica a la del ECH-USD (0,993) — de modo que ≈62% del
gap de betas (+0,472 en promedio por ETF) es atribuible a la
denominación cambiaria (el retorno del peso chileno descorrelaciona al
ETF local del factor EM en USD) y el residual ≈38% a microestructura
local (thin trading, precios NAV casi estables). La corrección de Dimson
apunta en la misma dirección (β del BCS-12: 0,604 → 0,982). La lectura
económica correcta: **el factor que divide a Chile es primero el peso,
después la microestructura de la plaza**.

**Sobre la hipótesis H2** (smart beta mirage más intenso en BCS), el
resultado corregido es **no concluyente**. Con la tasa libre de riesgo
correcta por jurisdicción (TPM del BCCh para los BCS), el alpha FF5F
promedio BCS es +1,57% anual vs −1,68% en NYSE/LSE (t=−1,32; p=0,226;
IC bootstrap 95% de la diferencia [−2,09; 7,64]). El +4,11% anual que
versiones anteriores reportaban era en su mayor parte (~60%) el
diferencial de tasas CLP-USD contado como alpha. La muestra no tiene
potencia para confirmar ni refutar el mirage; la pregunta queda abierta
y su resolución requiere datos pre-listing o más ETF BCS smart beta.

**Sobre la hipótesis H3** (momentum no significativo en LATAM), la
evidencia es **sugerente, no concluyente**: el t-estadístico medio de
β(Mom) en Carhart 4F para 9 ETF LATAM es −0,905 (p=0,0103), con signo
negativo en 7 de 9 ETF (binomial p=0,1797). El contraste no sobrevive
la corrección de Holm (umbral 0,0100, falla por 0,0003) y el IC
bootstrap 95% [−2,125; 0,547] toca el cero; en el universo completo de
19 ETF la señal se diluye (p=0,1364). El patrón es consistente con
anti-momentum o reversal de corto plazo en mercados ilíquidos
(Cakici-Tang-Yan 2016 [FF-033]), pero no constituye evidencia
estadística dura. La recomendación práctica (evitar estrategias momentum
L/S sobre ETF LatAm) se mantiene con carácter prudencial.

**Sobre el poder de pricing agregado (GRS):** con la convención estándar
del estadístico (covarianza de residuos con divisor $T-K-1$, $\Omega$
sin constante) y RF coherente, el test GRS **no rechaza ninguno de los
cuatro modelos** sobre los 19 ETF (F/p: CAPM 0,53/0,926; FF3F 0,72/0,765;
Carhart 0,88/0,606; FF5F 0,92/0,573), ni en los sub-universos BCS,
NYSE/LSE, Chile-pesado, smart beta o LATAM broad. Los modelos
factoriales EM sí capturan conjuntamente los alphas de la muestra; el
"rechazo conjunto" reportado en versiones anteriores era un artefacto de
implementación.

## 9.2 Contribuciones de la tesis

La tesis entrega tres contribuciones originales:

1. **Cuantificación y descomposición del diferencial jurisdiccional.**
   El contraste ECH-CLP vs ECH-USD e IT NOW IPSA en USD-equivalente
   entrega una descomposición limpia del gap de exposición al mercado:
   ≈62% denominación cambiaria, ≈38% microestructura local (thin
   trading corregido vía Dimson). Esta descomposición reinterpreta el
   "descuento de beta" de los ETF BCS: no es menor exposición al
   mercado, es overlay de moneda local más fricciones de plaza. Hasta
   donde alcanza nuestra revisión, esta es la primera cuantificación de
   este tipo para ETF chilenos.

2. **Advertencia metodológica documentada para estudios
   trans-jurisdiccionales.** El cycle 7 identificó y corrigió tres
   errores de implementación que son fáciles de cometer y difíciles de
   detectar: (i) tasa libre de riesgo no homogénea por moneda (inflaba
   los alphas BCS ~2,5 pp anuales y generaba una conclusión falsa sobre
   H2); (ii) signo invertido en la conversión cambiaria CLP→USD
   (invertía la conclusión del test cambiario); (iii) convención
   incorrecta del estadístico GRS (inflaba el F ~3,5 veces y producía
   rechazos espurios). Los tres errores sobrevivieron múltiples ciclos
   de revisión interna; su documentación — con la fórmula correcta, el
   código de validación y los números antes/después — es un insumo
   reutilizable para la literatura de ETF en mercados emergentes con
   listings en moneda local.

3. **Evidencia calibrada sobre momentum en LATAM.** Aunque no
   concluyente, el patrón de t-stats negativos de β(Mom) (media −0,905,
   7/9 negativos) se reporta con su incertidumbre completa — p-valor
   crudo y ajustado, binomial, bootstrap — ofreciendo una medición
   honesta que refina la lectura de French sobre la debilidad del
   momentum en EM y fija el punto de partida para un test con mayor
   potencia.

## 9.3 Limitaciones reconocidas

La tesis reconoce cuatro limitaciones dominantes:

- **Cobertura BCS incompleta.** 5/12 ETF BCS no se pudieron descargar
  de Yahoo Finance por cotizar en el sistema primario OTC. El universo
  efectivo es 19 ETF (12 NYSE/LSE + 7 BCS) en lugar de 24, y la
  potencia estadística de las pruebas BCS es asimétrica.
- **Microestructura de la BCS.** Dos ETF BCS (BCS-03, BCS-04) exhiben
  precios NAV casi estables (volatilidad anual de 1,1% y 3,9%) y un
  18% de retornos mensuales cero en el sub-universo; las regresiones
  sobre estas series sub-estiman las betas contemporáneas y solo se
  recuperan parcialmente con la corrección de Dimson.
- **Reformulación operativa de H2.** La H2 original requiere datos de
  pre-listing vs post-listing por ETF que no están disponibles. La
  reformulación transversal a "alpha FF5F BCS < alpha FF5F NYSE/LSE" es
  operativa pero pierde la riqueza conceptual del paper original y, con
  n=7 BCS, queda sin potencia.
- **GMM exactamente identificado.** El sistema FF5F con factores como
  instrumentos es exactamente identificado, por lo que GMM = OLS y el
  J-test es degenerado. Esta es una limitación del diseño, no del
  análisis, y se documenta como extensión futura en cap 8.

## 9.4 Líneas de continuación priorizadas

1. **Aumentar la cobertura BCS a 12 ETF** vía Bloomberg/Refinitiv o
   scraping directo de la BCS. Elimina la asimetría de potencia y
   permite re-testear H2 y H3 con n mayor.

2. **Replicar Huang-Song-Xiang (2024) en BCS** construyendo una base
   de subyacentes pre-listing. Convierte la H2 de una pregunta abierta
   en un test directo del mirage.

3. **Re-testear H3 con mayor potencia**: frecuencia semanal, universo
   ampliado de ETF LatAm, o portafolios por terciles de retorno pasado
   (test mimic UMD), que quedó especificado en §5.4.3 como extensión.

4. **GMM sobre-identificado con instrumentos macro** (VIX, term
   spread, TED spread), que dota a la tesis de un test de
   sobre-identificación interpretable.

## 9.5 Reflexión final

La aplicación de la familia de modelos Fama-French a ETF
latinoamericanos y emergentes entrega un resultado maduro y honesto:
los modelos funcionan — el GRS no los rechaza y los R² suben al añadir
factores — y el diferencial jurisdiccional que motivó la tesis existe,
pero es en su mayor parte un fenómeno de **moneda y microestructura**,
no de exposición factorial genuina. De las tres hipótesis, una se
confirma y se reinterpreta (H1), una queda abierta (H2) y una queda
sugerente (H3). La tesis documenta además, con nivel de detalle poco
común, cómo tres errores de implementación cambiaron conclusiones
sustantivas a lo largo del proceso — y cómo la corrección sistemática
restituyó la inferencia correcta. Esa trazabilidad completa del error y
su corrección es, en sí misma, una contribución al estándar de
reproducibilidad de la investigación empírica en finanzas.

## 9.6 Notas de capítulo

- **Cifras de cierre:** 19 ETF analizados, 76 regresiones HAC, tests
  GRS sin rechazo en 4 modelos y 8 sub-universos, H1 confirmada en
  Mkt-RF con descomposición 62%/38%, H2 no concluyente (p=0,226), H3
  sugerente (p=0,0103), 9 figuras, 10 capítulos académicos.
- **Cumplimiento de SR:** SR-01 a SR-07 cubiertos a lo largo de los
  ciclos de la tesis. Ver `GOVERNANCE.md` para la definición
  operacional de cada regla.
- **Reproducibilidad:** scripts en `scripts/`, datos en `data/`
  (raw/processed), notebook reproducible en
  `notebooks/notebook_reproducible.ipynb`, anexos en
  `deliverables/anexos.zip`. Historial de correcciones en `reviews/`.
